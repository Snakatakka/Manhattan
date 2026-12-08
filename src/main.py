from parser import *

def main():
    parser = Parser("cat.manhattan")
    grid = parser.parse()
    print(grid)

main()