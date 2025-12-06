from collections import deque
import heapq
import time
from node import Node
from maze import Maze
from colors import Colors

class Solver:
    
    def __init__(self, maze):
        self.maze = maze
    
    def reconstruct_path(self, end_node):
        """Traces the path back from a node to its start. reverses the path so that it is from beginning to end"""
        path = []
        
        current_node = end_node
        
        #trace back to beginning
        while current_node is not None:
            path.append(current_node.location)
            current_node = current_node.parent
        
        # reverse the path so that start is at the beginning of the list
        return path[::-1]
    
    def dfs_solve(self, printMaze=False, printEvery=10):
        
        start_location = self.maze.start
        
        #get the first node
        first_node = Node(start_location, None)
        
        #create frontier with the first node - fronteir is a regular list/stack - LIFO
        frontier = [first_node]
        
        # track where we have already searched
        explored_nodes = set()
        
        #for printing every 10
        nodes_visited = 0
        
        while frontier:
                        
            current_node = frontier.pop()
            
            if (current_node.location == self.maze.goal):
                path = self.reconstruct_path(current_node)
                return current_node, path, len(explored_nodes)
            
            #now that we've popped this node from the frontier we consider it explored.
            explored_nodes.add(current_node.location)
            
            #find the next moves
            valid_moves = self.maze.find_neighbors(current_node.location)
            
            for move in valid_moves:
                if move not in explored_nodes:
                    next_node = Node(move, current_node)
                    frontier.append(next_node)
                
            #toDo create custom print current maze path method - trace back the current node and print it with '0' for nodes explored in this current search
            if printMaze:
                if nodes_visited % printEvery == 0:
                    Solver.print_maze_path(self.maze, current_node)
            nodes_visited += 1
            
        #if the loop ends without finding a solution then none exists
        return None, None, nodes_visited
    
    def bfs_solve(self, printMaze=False, printEvery=10):
        
        start_location = self.maze.start
        
        #get the first node
        first_node = Node(start_location, None)
        
        #create frontier with the first node - frontier is a deque - FIFO
        frontier = deque([first_node])
        
        # track where we have already searched
        explored_nodes = set()
        
        #for printing every 10
        nodes_visited = 0
        
        while frontier:
                        
            current_node = frontier.popleft()
            
            if (current_node.location == self.maze.goal):
                path = self.reconstruct_path(current_node)
                return current_node, path, len(explored_nodes)
            
            #now that we've popped this node from the frontier we consider it explored.
            explored_nodes.add(current_node.location)
            
            #find the next moves
            valid_moves = self.maze.find_neighbors(current_node.location)
            
            for move in valid_moves:
                if move not in explored_nodes:
                    next_node = Node(move, current_node)
                    frontier.append(next_node)
                
            if printMaze:
                if nodes_visited % printEvery == 0:
                    Solver.print_maze_path(self.maze, current_node)
            nodes_visited += 1
            
        #if the loop ends without finding a solution then none exists
        return None, None, nodes_visited
    
    def greedy_solve(self, printMaze=False, printEvery=10):
        # track where we have already searched
        explored_nodes = set()
        
        #create frontier with the first node. Here we use heapq as a priority queue without a g func
        frontier = []
        nodes_visited = 0
        
        g = 0
        h = self._calculate_heuristic(self.maze.start)
        start_node = Node(self.maze.start, None, g, h)
        
        heapq.heappush(frontier, start_node)
        
        while frontier:
                        
            current_node = heapq.heappop(frontier)
            
            if (current_node.location == self.maze.goal):
                path = self.reconstruct_path(current_node)
                return current_node, path, nodes_visited
            
            #now that we've popped this node from the frontier we consider it explored.
            explored_nodes.add(current_node.location)
            
            #find the next moves
            valid_moves = self.maze.find_neighbors(current_node.location)
            
            for move in valid_moves:
                if move not in explored_nodes:
                    # Calculate costs for the neighbor node - g is always 0 for greedy
                    g = 0
                    h = self._calculate_heuristic(move)
                    
                    next_node = Node(move, current_node, g, h)
                    
                    heapq.heappush(frontier, next_node)

            if printMaze:
                if nodes_visited % printEvery == 0:
                    Solver.print_maze_path(self.maze, current_node)
            nodes_visited += 1
            
        #if the loop ends without finding a solution then none exists
        return None, None, nodes_visited
    
    
    def astar_solve(self, printMaze=False, printEvery=10):
        # track where we have already searched
        explored_nodes = set()
        
        #create frontier with the first node
        frontier = []
        nodes_visited = 0
        
        g = 0
        h = self._calculate_heuristic(self.maze.start)
        start_node = Node(self.maze.start, None, g, h)
        
        heapq.heappush(frontier, start_node)
        
        while frontier:
                        
            current_node = heapq.heappop(frontier)
            
            if (current_node.location == self.maze.goal):
                path = self.reconstruct_path(current_node)
                return current_node, path, nodes_visited
            
            #now that we've popped this node from the frontier we consider it explored.
            explored_nodes.add(current_node.location)
            
            #find the next moves
            valid_moves = self.maze.find_neighbors(current_node.location)
            
            for move in valid_moves:
                if move not in explored_nodes:
                    # Calculate costs for the neighbor node
                    g = current_node.g + 1
                    h = self._calculate_heuristic(move)
                    
                    next_node = Node(move, current_node, g, h)
                    
                    heapq.heappush(frontier, next_node)

            if printMaze:
                if nodes_visited % printEvery == 0:
                    Solver.print_maze_path(self.maze, current_node)
            nodes_visited += 1
            
        #if the loop ends without finding a solution then none exists
        return None, None, nodes_visited
    
    @staticmethod
    def print_maze_path(maze, current_node, solution=False, slow=True, clearScr=True):
        """Creates a copy of the maze and prints the current path."""
        
        # Create a deep copy
        grid_copy = [row[:] for row in maze.grid]
        
        # Trace the path back from the current node and draw it, looping though parents
        path_tracer = current_node
        while path_tracer is not None:
            r, c = path_tracer.location
            if grid_copy[r][c] not in ['S', 'G']:
                grid_copy[r][c] = "*" if solution else "o"
            # re-assign to the parent
            path_tracer = path_tracer.parent

        # Print the modified grid
        if clearScr:
            maze.clear_console()
        for row in grid_copy:
            colored_row = []
            for char in row:
                if char == '#':
                    colored_row.append(f"{Colors.GREY}{char}{Colors.RESET}")
                elif char == 'S' or char == 'G':
                    colored_row.append(f"{Colors.YELLOW}{char}{Colors.RESET}")
                elif char == '*': # Final solution path
                    colored_row.append(f"{Colors.GREEN}{char}{Colors.RESET}")
                elif char == 'o': # Explored path
                    colored_row.append(f"{Colors.BLUE}{char}{Colors.RESET}")
                else:
                    colored_row.append(char) # Empty space
        
            print(" ".join(colored_row))
        if (slow):
            time.sleep(0.2) #sleep for a moment so that the console is visible - ToDo: remove this if causing lag
            
    def _calculate_heuristic(self, location):
        """Calculates the Manhattan distance from a location to the goal."""
        goal_row, goal_col = self.maze.goal
        loc_row, loc_col = location
        return abs(loc_row - goal_row) + abs(loc_col - goal_col)


                        