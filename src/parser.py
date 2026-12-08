class Parser:
    filename = None

    def __init__(self, filename):
        self.filename = filename
    
    def parse(self):
        grid = []
        with open(self.filename, "r") as file:
            for line in file:
                grid.append(line.strip().split(" "))
        return grid