from enum import Enum

class Pointer:
    class Direction(Enum):
        LEFT = (-1, 0)
        RIGHT = (1, 0)
        UP = (0, -1)
        DOWN = (0, 1)

    x = None
    y = None
    current_direction = Direction.RIGHT

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def increment(self):
        self.x += self.current_direction.value[0]
        self.y += self.current_direction.value[1]
    
    def set_position(self, x, y):
        self.x = x
        self.y = y
    
    def change_direction(self, direction):
        if direction == "left":
            self.current_direction = self.Direction.LEFT
        elif direction == "right":
            self.current_direction = self.Direction.RIGHT
        elif direction == "up":
            self.current_direction = self.Direction.UP
        else:
            self.current_direction = self.Direction.DOWN