Project Structure & Development Guidelines

To keep the project organized, modular, and easy to maintain, each algorithm, data structure or class will have its own dedicated folder.

Each folder should contain:

    Main implementation — algo.py or data_structure.py
Contains the complete implementation of the algorithm or data structure.
It should be written in a reusable way so it can be imported and used by other parts of the project.
    Input-Output-example.txt
Contains what the algorithm need as arguments, what it is expected to return, and a simple example of its process
    Complexity analysis — complexity.txt
Contains the Time Complexity and Space Complexity of the implementation.
Any important observations or assumptions can also be documented here.
    Tests — test.py
Contains test cases to verify that the implementation works correctly.
Tests should cover normal cases as well as relevant edge cases.
    Visualization (when applicable)
A visualization, diagram, image, or other representation that helps explain how the algorithm/data structure works.
This is optional and should only be added when it provides useful insight.
    for the classes a folder should contain its implementation as well as a code that generate a specific number of
objects

Example Structure
project/
│
├── algorithms/
│   ├── dijkstra/
│   │   ├── dijkstra.py
│   │   ├── complexity.txt
│   │   ├── test.py
│   │   └── visualization.png
│   │
│   ├── bfs/
│   │   ├── bfs.py
│   │   ├── complexity.txt
│   │   └── test.py
│   │
│   └── ...
│
├── data_structures/
│   ├── graph/
│   │   ├── graph.py
│   │   ├── complexity.txt
│   │   └── test.py
│   │
│   └── ...
│
│── README.md
│
└── main.py

Main Principle

Each implementation should be independent, reusable, and well-documented.

This structure allows us to:

Develop algorithms and data structures independently.
Test each implementation separately.
Analyze and document its complexity.
Reuse implementations by importing them into other modules.
Keep the repository organized as the project grows.