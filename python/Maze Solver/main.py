import time
from maze import Maze
from solver import Solver

if(__name__ == "__main__"):
    
    #default maze
    maze = Maze()
    
    #10 by 10
    # maze = Maze("Lab 2\\10by10.txt")
    
    #20 by 20
    # maze = Maze("Lab 2\\20by20.txt")
    
    #100by100
    # maze = Maze("Lab 2\\100by100.txt")
    
    solver = Solver(maze)
    
    test_one = True
    
    if test_one:
        start_time = time.perf_counter()
        
        # Depth First Search:
        # end_node, path, nodes_explored = solver.dfs_solve(printMaze=True, printEvery=1)
        
        # Breadth First Search:
        # end_node, path, nodes_explored = solver.bfs_solve(printMaze=True, printEvery=1)
        
        #Greedy Search
        # end_node, path, nodes_explored = solver.greedy_solve(printMaze=True, printEvery=1)

        
        # A* Search:
        end_node, path, nodes_explored = solver.astar_solve(printMaze=True, printEvery=1)
        
        end_time = time.perf_counter()
        duration = end_time - start_time
        
        
        if(end_node and path):
            solver.print_maze_path(maze, end_node, solution=True)
            print(f"  Time Taken:     {duration} seconds")
            print(f"  Nodes Explored: {nodes_explored}")
            print(f"  Path Length:    {len(path)}")
        else:
            print("No solution exists")
    else:
        
        
        # Depth First Search:
        dfs_start_time = time.perf_counter()
        dfs_end_node, dfs_path, dfs_nodes_explored = solver.dfs_solve(printMaze=False)
        dfs_end_time = time.perf_counter()
        dfs_duration = dfs_end_time - dfs_start_time
        
        # Breadth First Search:
        bfs_start_time = time.perf_counter()
        bfs_end_node, bfs_path, bfs_nodes_explored = solver.bfs_solve(printMaze=False)
        bfs_end_time = time.perf_counter()
        bfs_duration = bfs_end_time- bfs_start_time
        
        # Greedy Search:
        greedy_start_time = time.perf_counter()
        greedy_end_node, greedy_path, greedy_nodes_explored = solver.greedy_solve(printMaze=False)
        greedy_end_time = time.perf_counter()
        greedy_duration = greedy_end_time - greedy_start_time
        
        # A* Search:
        astar_start_time = time.perf_counter()
        astar_end_node, astar_path, astar_nodes_explored = solver.astar_solve(printMaze=False)
        astar_end_time = time.perf_counter()
        astar_duration = astar_end_time - astar_start_time
        
        if(dfs_end_node and dfs_path):
            print(f" --  Depth First Search  --")
            solver.print_maze_path(maze, dfs_end_node, solution=True, clearScr=False)
            print("--------------------")
            print(f"  Algorithm: Depth First Search")
            print(f"  Time Taken:     {dfs_duration} seconds")
            print(f"  Nodes Explored: {dfs_nodes_explored}")
            print(f"  Path Length:    {len(dfs_path)}")
            print("--------------------")
            print("\n\n")
        else:
            print("DFS did not find a solution")
            
        if(bfs_end_node and bfs_path):
            print(f" --  Breadth First Search  --")
            solver.print_maze_path(maze, bfs_end_node, solution=True, clearScr=False)
            print("--------------------")
            print(f"  Algorithm: Breadth First Search")
            print(f"  Time Taken:     {bfs_duration} seconds")
            print(f"  Nodes Explored: {bfs_nodes_explored}")
            print(f"  Path Length:    {len(bfs_path)}")
            print("--------------------")
            print("\n\n")
        else:
            print("BFS did not find a solution")
            
        if(greedy_end_node and greedy_path):
            print(f" --  Greedy Search  --")
            solver.print_maze_path(maze, greedy_end_node, solution=True, clearScr=False)
            print("--------------------")
            print(f"  Algorithm: Greedy Search")
            print(f"  Time Taken:     {greedy_duration} seconds")
            print(f"  Nodes Explored: {greedy_nodes_explored}")
            print(f"  Path Length:    {len(greedy_path)}")
            print("--------------------")
            print("\n\n")
        else:
            print("Greedy did not find a solution")
            
        if(astar_end_node and astar_path):
            print(f" --  A* Search  --")
            solver.print_maze_path(maze, astar_end_node, solution=True, clearScr=False)
            print("--------------------")
            print(f"  Algorithm: A* Search")
            print(f"  Time Taken:     {astar_duration} seconds")
            print(f"  Nodes Explored: {astar_nodes_explored}")
            print(f"  Path Length:    {len(astar_path)}")
            print("--------------------")
            print("\n\n")
        else:
            print("A* did not find a solution")