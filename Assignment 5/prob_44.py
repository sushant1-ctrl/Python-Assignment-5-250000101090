# Question 44: Write a program to demonstrate __len__ and __getitem__

class CustomList:
    def __init__(self, *items):
        self.items = list(items)
    
    def __len__(self):
        return len(self.items)
    
    def __getitem__(self, index):
        return self.items[index]
    
    def __setitem__(self, index, value):
        self.items[index] = value
    
    def append(self, item):
        self.items.append(item)

# Test custom list
my_list = CustomList(10, 20, 30, 40, 50)

print(f"Length: {len(my_list)}")
print(f"First item: {my_list[0]}")
print(f"Last item: {my_list[-1]}")

my_list[2] = 99
print(f"After modification: {[my_list[i] for i in range(len(my_list))]}")
