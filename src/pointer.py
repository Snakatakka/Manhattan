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

    def get_direction(self):
        return (self.current_direction.value[0], self.current_direction.value[1])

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
    
    def right_slash(self):
        if self.current_direction == self.Direction.LEFT:
            self.change_direction("up")
        elif self.current_direction == self.Direction.RIGHT:
            self.change_direction("down")
        elif self.current_direction == self.Direction.UP:
            self.change_direction("left")
        else:
            self.change_direction("right")
    
    def left_slash(self):
        if self.current_direction == self.Direction.LEFT:
            self.change_direction("down")
        elif self.current_direction == self.Direction.RIGHT:
            self.change_direction("up")
        elif self.current_direction == self.Direction.UP:
            self.change_direction("right")
        else:
            self.change_direction("left")

    
    def make_left(self):
        if self.current_direction == self.Direction.LEFT:
            self.change_direction("up")
        elif self.current_direction == self.Direction.RIGHT:
            self.change_direction("down")
        elif self.current_direction == self.Direction.UP:
            self.change_direction("left")
        else:
            self.change_direction("right")
    
    def make_right(self):
        if self.current_direction == self.Direction.LEFT:
            self.change_direction("up")
        elif self.current_direction == self.Direction.RIGHT:
            self.change_direction("down")
        elif self.current_direction == self.Direction.UP:
            self.change_direction("right")
        else:
            self.change_direction("left")