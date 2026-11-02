import folium

def visualize_routes(G, routes, road_paths, location_nodes):

    depot = location_nodes[0]

    center = [
        G.nodes[depot]["y"],
        G.nodes[depot]["x"]
    ]

    m = folium.Map(
        location=center,
        zoom_start=14,
        tiles=None
    )

    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
        attr="Tiles © Esri",
        name="Esri Light Gray",
        overlay=False,
        control=True
    ).add_to(m)

    colors = [
        "red", "blue", "green",
        "purple", "orange", "darkred"
    ]

    # Depot
    folium.Marker(
        center,
        popup="Depot",
        icon=folium.Icon(color="black", icon="home")
    ).add_to(m)

    # Customers
    for i in range(1, len(location_nodes)):

        node = location_nodes[i]

        folium.CircleMarker(
            location=[
                G.nodes[node]["y"],
                G.nodes[node]["x"]
            ],
            radius=6,
            popup=f"Customer {i}",
            color="black",
            fill=True
        ).add_to(m)

    # Vehicle routes
    for i, road_path in enumerate(road_paths):

        coordinates = [
            (G.nodes[node]["y"], G.nodes[node]["x"])
            for node in road_path
        ]

        folium.PolyLine(
            coordinates,
            color=colors[i % len(colors)],
            weight=4,
            opacity=0.8,
            tooltip=f"Vehicle {i + 1}: {routes[i]}"
        ).add_to(m)

    return m