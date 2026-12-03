# Question 38: Write a program to create a custom iterator class

class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        else:
            self.current += 1
            return self.current - 1

# Test custom iterator
print("Counting from 1 to 5:")
for num in Counter(1, 5):
    print(num, end=" ")
print()
