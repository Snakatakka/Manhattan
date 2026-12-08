from parser import *
from stack import *
from pointer import *

parser = Parser("cat.manhattan")
stack = Stack()
pointer = Pointer(0, 0)
grid = []

def init():
    global grid
    grid = parser.parse()

    for row in range(len(grid)):
        for item in range(len(grid[row])):
            if grid[row][item] == ">":
                pointer.set_position(item, row)

def main():
    init()
    # print(grid[pointer.y][pointer.x])
    # pointer.change_direction("left")
    # pointer.increment()
    # print(grid[pointer.y][pointer.x])
main()