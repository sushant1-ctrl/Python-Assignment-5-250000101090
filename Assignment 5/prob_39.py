# Question 39: Write a program to demonstrate context managers with classes

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()

# Test context manager
with FileManager('test.txt', 'w') as f:
    f.write('Hello, World!\n')
    f.write('This is a test file.')

print("File written successfully")

with FileManager('test.txt', 'r') as f:
    content = f.read()
    print(f"File content:\n{content}")
