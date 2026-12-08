class Stack:
    stack = []

    # Utilities

    def get_last_two(self):
        last = len(self.stack) - 1
        x = self.stack[last]
        y = self.stack[last - 1]
        self.pop()
        self.pop()
        return (x, y)

    def push(self, v):
        self.stack.append(v)
        return

    def pop(self):
        self.stack.pop()
    
    def clone(self):
        self.push(stack[-1])
    
    # If statements
    
    def is_truthy(self):
        return bool(self.stack[-1])
    
    def is_equal(self):
        x, y = self.get_last_two()
        if x == y:
            self.push(1)
        else:
            self.push(0)

    # All the functions about math

    def add(self):
        x, y = self.get_last_two()
        z = x + y
        self.push(z)

    def sub(self):
        x, y = self.get_last_two()
        z = y - x
        self.push(z)
    
    def div(self):
        x, y = self.get_last_two()
        z = y / x
        self.push(z)
    
    def mult(self):
        x, y = self.get_last_two()
        z = x * y
        self.push(z)
    
    # I/O

    def get_input(self):
        i = int(input())
        self.push(i)

    def out_as_ascii(self):
        print(chr(self.stack[-1]))

    def out_as_int(self):
        print(self.stack[-1])