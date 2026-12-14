# BFS Grid Pathfinding

A Python implementation of the Breadth-First Search (BFS) algorithm for finding the shortest path between two points on a 2D grid. Built from scratch using standard Python lists, sets, and dictionaries without external libraries.

## How It Works

The program is split into two classes:

- **`Grid`**: Stores the 2D map layout, finds the start (`S`) and goal (`G`) coordinates, checks valid neighboring moves (`InBounds`, `CanWalk`, `Surrounding`), and prints the grid (`Display`).
- **`PathFinder`**: Runs the BFS search (`BFS`) using a queue (`Next_Explore`) and a `Visited` set to explore layer by layer, guaranteeing the shortest route on an unweighted grid. Each step is saved in a `Came_From` dictionary (`child: parent`), which `FindPath` backtracks from `G` to `S` and reverses to build the final route.

## Grid Legend

- `S` - Start
- `G` - Goal
- `#` - Wall (blocked)
- `.` - Open space
- `&` - Shortest path

## Example Output

Running the script on the default 5x5 grid (`map_1`) prints the solved path:

```text
S . . # . 
& # . # . 
& # . . . 
& & # # . 
# & & & G 
```

## Running the Code

No external dependencies are needed. Run the file with Python 3:

```bash
python bfs_pathfinder.py
```
