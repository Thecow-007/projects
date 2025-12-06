class Node:
    
    def __init__(self, location, parent, g=0, h=0):
        """Constructor for Node class, assigns current possition in maze and parent node"""
        self.location = location
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h
        
        
    def __lt__(self, other):
        """Comparator for the priority queue to sort nodes by their cost + heuristitc."""
        return self.f < other.f
