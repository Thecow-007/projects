import os


class Maze:
    
    def __init__(self, filename=None):
        """
        Initializes a Maze object.
        Loads from a file if a filename is provided, otherwise loads a default maze.
        """
        if filename:
            with open(filename, 'r') as f:
                maze_str = f.read()
        else:
            maze_str = """
                        #############
                        #S..#.......#
                        #.#.#.#####.#
                        #.#...#...#.#
                        #.#####.#.#.#
                        #.....#.#...#
                        ###.#.#.###.#
                        #...#.#.....#
                        #.#.#.#####.#
                        #.#...#...#.#
                        #.#####.#.#G#
                        #...........#
                        #############
                    """
        # Get the lines of the grid
        lines = [line.strip() for line in maze_str.strip().split('\n')]
        # Split the lines into a grid
        self.grid = [list(line) for line in lines]
        
        # find start and goal
        self.start = self.find_char('S')
        self.goal = self.find_char('G')

        if not self.start or not self.goal:
            raise ValueError("Maze must have a start 'S' and a goal 'G'.")
        
    def find_neighbors(self, location):
        """Returns a list of up to 4 valid neighbors for a location in the maze. Does not return locations with walls"""
        row, col = location #unpack the location tuple
        neighbors = []
        
        #list of tuples for all the possible moves in the maze
        potential_moves = [
            (row - 1, col), # Up
            (row + 1, col), # Down
            (row, col - 1), # Left
            (row, col + 1) # Right
        ]
        
        for r, c in potential_moves:
            #check that the move is still within the grid
            if ( (0 <= r < len(self.grid)) and (0 <= c < len(self.grid[0])) ):
                #check if the move is not a wal
                if( self.grid[r][c] != "#" ):
                    # Add the valid neighbor's coords to the list
                    neighbors.append((r, c))
                    
        return neighbors

    def find_char(self, char):
        """Helper method to find the coordinates of a specific character."""
        for r, row in enumerate(self.grid):
            for c, val in enumerate(row):
                if val == char:
                    return (r, c)
        return None
        
    def print(self):
        """Prints the current state of the maze grid."""
        Maze.clear_console()
        for row in self.grid:
            print("".join(row))
    
    @staticmethod
    def clear_console():
        """
        Static method to clear the console screen.
        """
        try:
            os.system('cls' if os.name == 'nt' else 'clear') #Uses OS appropriate commands
        except Exception:
            pass
