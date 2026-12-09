from parser import *
from stack import *
from pointer import *

parser = Parser("fourfunctioncalculator.manhattan")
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

    while True:
        pointer.increment()
        command = grid[pointer.y][pointer.x]
        
        if command == "#":
            break
        else:
            try:
                x = int(command)
                stack.push(x)
            except:
                if command == "/":
                    pointer.left_slash()
                elif command == "\\":
                    pointer.right_slash()
                elif command == "%":
                    x, y = pointer.get_direction()
                    if x == -1 or y == -1:
                        pointer.left_slash()
                elif command == "p":
                    stack.pop()
                elif command == "i":
                    stack.get_input()
                elif command == "o":
                    stack.out_as_int()
                elif command == "a":
                    stack.out_as_ascii()
                elif command == "c":
                    stack.clone()
                elif command == "+":
                    stack.add()
                elif command == "-":
                    stack.sub()
                elif command == "*":
                    stack.mult()
                elif command == ",":
                    stack.div()
                elif command == "?":
                    if not stack.is_truthy():
                        pointer.make_right()
                elif command == "=":
                    stack.is_equal()
                elif command == "." or command == ">":
                    continue
                else:
                    raise Exception(f"\"{command}\" is not a valid command")
        continue
main()