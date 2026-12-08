from parser import *
from stack import *

parser = Parser("cat.manhattan")
stack = Stack()
grid = []

def init():
    global grid
    grid = parser.parse()

def main():
    init()
    print(grid[0][0])
main()