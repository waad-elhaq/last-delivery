import json
import math
import re
import sys
import threading
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
PROJECT_ROOT = ROOT.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from cvrp.cws import clarke_wright
from cvrp.distance_matrix import calculate_distance_matrix
from cvrp.road_network import (
    download_road_network,
    reconstruct_route,
    snap_locations,
)
import osmnx as ox


ROAD_GRAPHS = {}
ROAD_GRAPH_LOCK = threading.Lock()
ROAD_CACHE_DIR = ROOT / ".road-cache"


def distance_matrix(orders):
    """Build a symmetric Euclidean matrix for the schematic map."""

    locations = [(450.0, 285.0)] + [
        (float(order["x"]), float(order["y"])) for order in orders
    ]

    return [
        [
            math.hypot(source[0] - target[0], source[1] - target[1])
            for target in locations
        ]
        for source in locations
    ]


def road_solution_data(payload, orders):
    place = payload.get("place", "Tunis, Tunisia")
    depot = payload.get("depot", {"lat": 36.8065, "lon": 10.1815})
    locations = [depot] + orders

    if place not in ROAD_GRAPHS:
        with ROAD_GRAPH_LOCK:
            if place not in ROAD_GRAPHS:
                safe_place = re.sub(r"[^a-z0-9]+", "-", place.lower()).strip("-")
                cache_file = ROAD_CACHE_DIR / f"{safe_place}.graphml"
                if cache_file.exists():
                    print(f"[web] loading cached road network: {cache_file}")
                    ROAD_GRAPHS[place] = ox.load_graphml(cache_file)
                else:
                    print(f"[web] downloading road network for {place}...")
                    graph = download_road_network(place)
                    ROAD_CACHE_DIR.mkdir(exist_ok=True)
                    ox.save_graphml(graph, cache_file)
                    ROAD_GRAPHS[place] = graph

    graph = ROAD_GRAPHS[place]
    location_nodes = snap_locations(graph, depot, orders)
    distances = calculate_distance_matrix(graph, location_nodes).tolist()

    return graph, location_nodes, distances


def road_paths_for_events(graph, location_nodes, events):
    """Build and project road geometries for every route state in the trace."""

    path_cache = {}
    raw_paths = []

    for event in events:
        for route in event.get("routes", []):
            key = tuple(route)
            if key not in path_cache:
                path_cache[key], _ = reconstruct_route(graph, location_nodes, list(route))
            raw_paths.append(path_cache[key])

    graph_points = [
        (graph.nodes[node]["y"], graph.nodes[node]["x"])
        for path in raw_paths
        for node in path
    ]
    graph_points.extend(
        (graph.nodes[node]["y"], graph.nodes[node]["x"])
        for node in location_nodes
    )

    min_lat = min(point[0] for point in graph_points)
    max_lat = max(point[0] for point in graph_points)
    min_lon = min(point[1] for point in graph_points)
    max_lon = max(point[1] for point in graph_points)
    lat_span = max(max_lat - min_lat, 0.0001)
    lon_span = max(max_lon - min_lon, 0.0001)

    def project(lat, lon):
        return [
            round(75 + ((lon - min_lon) / lon_span) * 750, 2),
            round(500 - ((lat - min_lat) / lat_span) * 420, 2),
        ]

    projected_cache = {
        key: [project(graph.nodes[node]["y"], graph.nodes[node]["x"]) for node in path]
        for key, path in path_cache.items()
    }

    for event in events:
        event["paths"] = [projected_cache[tuple(route)] for route in event.get("routes", [])]
        event["geo_paths"] = [
            [
                [graph.nodes[node]["y"], graph.nodes[node]["x"]]
                for node in path_cache[tuple(route)]
            ]
            for route in event.get("routes", [])
        ]

    map_points = [
        project(graph.nodes[node]["y"], graph.nodes[node]["x"])
        for node in location_nodes
    ]
    geo_points = [
        [graph.nodes[node]["y"], graph.nodes[node]["x"]]
        for node in location_nodes
    ]
    return map_points, geo_points


def solve(payload):
    orders = payload.get("orders", [])
    supplied_capacities = payload.get("capacities")
    if supplied_capacities:
        vehicle_capacities = [int(value) for value in supplied_capacities]
    else:
        capacity = int(payload.get("capacity", 0))
        vehicle_count = int(payload.get("vehicle_count", 0))
        vehicle_capacities = [capacity] * vehicle_count

    if not orders:
        raise ValueError("At least one order is required.")
    if not vehicle_capacities or any(value <= 0 for value in vehicle_capacities):
        raise ValueError("Vehicle capacities must be positive.")
    if not vehicle_capacities:
        raise ValueError("At least one vehicle is required.")
    if any(int(order.get("demand", 0)) <= 0 for order in orders):
        raise ValueError("Every order demand must be positive.")
    if any(int(order["demand"]) > max(vehicle_capacities) for order in orders):
        raise ValueError("An order is larger than every vehicle capacity.")

    demands = [0] + [int(order["demand"]) for order in orders]
    mode = payload.get("mode", "schematic")
    graph = location_nodes = None
    if mode == "road":
        graph, location_nodes, distances = road_solution_data(payload, orders)
    else:
        distances = distance_matrix(orders)

    trace = []
    routes = clarke_wright(
        distances,
        demands,
        trace=trace,
        vehicle_capacities=vehicle_capacities,
        balance=payload.get("balance", True),
    )

    events = []
    for item in trace:
        event = item["event"]
        if event == "initial_routes":
            events.append({"type": "initial", "routes": item["routes"]})
        elif event == "consider_saving":
            events.append(
                {
                    "type": "consider",
                    "candidate": {
                        "saving": item["saving"],
                        "i": item["from_customer"],
                        "j": item["to_customer"],
                    },
                    "routes": item["routes"],
                }
            )
        elif event == "reject_saving":
            events.append(
                {
                    "type": "reject",
                    "reason": item["reason"],
                    "routes": item["routes"],
                }
            )
        elif event == "merge_routes":
            events.append(
                {
                    "type": "merge",
                    "candidate": {
                        "saving": item["saving"],
                        "i": item["from_customer"],
                        "j": item["to_customer"],
                    },
                    "merged": item["merged_route"],
                    "routes": item["routes"],
                }
            )
        elif event == "rebalance_move":
            events.append(
                {
                    "type": "rebalance",
                    "customer": item["customer"],
                    "routes": item["routes"],
                    "loads": item["loads"],
                    "lengths": item["lengths"],
                    "assigned_capacities": item["assigned_capacities"],
                    "affected_routes": item["affected_routes"],
                }
            )
        elif event == "stop_vehicle_limit":
            events.append({"type": "stop", "routes": item["routes"]})
        elif event == "complete":
            events.append(
                {
                    "type": "complete",
                    "routes": item["routes"],
                    "assigned_capacities": item["assigned_capacities"],
                }
            )

    map_points = None
    geo_points = None
    if mode == "road":
        map_points, geo_points = road_paths_for_events(graph, location_nodes, events)

    return {
        "routes": routes,
        "vehicle_capacities": vehicle_capacities,
        "events": events,
        "mode": mode,
        "map_points": map_points,
        "geo_points": geo_points,
    }


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlparse(self.path).path == "/api/health":
            self.send_json(200, {"ok": True})
            return

        if urlparse(self.path).path not in ("/", "/index.html"):
            self.send_error(404)
            return

        body = (ROOT / "index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if urlparse(self.path).path != "/api/solve":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
            self.send_json(200, solve(payload))
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            self.send_json(400, {"error": str(error)})
        except Exception as error:
            print("[web] solve failed:")
            traceback.print_exc()
            self.send_json(500, {"error": f"Road-network solve failed: {error}"})

    def log_message(self, format, *args):
        print(f"[web] {self.address_string()} - {format % args}")


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Last Delivery visualizer: http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server.")
    finally:
        server.server_close()
