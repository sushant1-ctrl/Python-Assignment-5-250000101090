# Question 26: Write a program to create a Stack class

class Stack:
    def __init__(self):
        self.items = []
    
    def is_empty(self):
        return len(self.items) == 0
    
    def push(self, item):
        self.items.append(item)
        print(f"Pushed: {item}")
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        else:
            return "Stack is empty"
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return "Stack is empty"
    
    def size(self):
        return len(self.items)

# Test stack
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print(f"Top element: {stack.peek()}")
print(f"Stack size: {stack.size()}")
print(f"Popped: {stack.pop()}")
print(f"New top: {stack.peek()}")
