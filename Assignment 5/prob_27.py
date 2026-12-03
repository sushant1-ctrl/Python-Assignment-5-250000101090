# Question 27: Write a program to create a Queue class

class Queue:
    def __init__(self):
        self.items = []
    
    def is_empty(self):
        return len(self.items) == 0
    
    def enqueue(self, item):
        self.items.append(item)
        print(f"Enqueued: {item}")
    
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            return "Queue is empty"
    
    def front(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return "Queue is empty"
    
    def size(self):
        return len(self.items)

# Test queue
queue = Queue()
queue.enqueue("First")
queue.enqueue("Second")
queue.enqueue("Third")
print(f"Front element: {queue.front()}")
print(f"Queue size: {queue.size()}")
print(f"Dequeued: {queue.dequeue()}")
print(f"New front: {queue.front()}")
