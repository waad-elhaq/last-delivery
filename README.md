To run this project run this command in the terminal: python web/server.py
and open http://127.0.0.1:8000 in the browser

In the delivery services sector, organizations face the challenge of finding the optimal way to distribute their orders among their available transport vehicles while determining the best routes for each vehicle to take.

To address these challenges, we developed Last Delivery, an ERP solution designed to solve these optimization problems using heuristic algorithms.


To model the delivery system and represent its main components, we identified four essential entities: Vehicle, Order, Roundabout, and Route.

Vehicle represents the available transport vehicles and their carrying capacity.
Order represents a delivery request, including its volume and destination.
Roundabout represents a location in our road network, defined by its coordinates.
Route represents a connection between two roundabouts and is used to model the road network.