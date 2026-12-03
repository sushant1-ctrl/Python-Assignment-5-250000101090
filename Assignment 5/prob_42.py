# Question 42: Write a program to demonstrate namespace and scope

class MyClass:
    class_var = "Class variable"
    
    def __init__(self):
        self.instance_var = "Instance variable"
    
    def show_vars(self):
        local_var = "Local variable"
        print(f"Local: {local_var}")
        print(f"Instance: {self.instance_var}")
        print(f"Class: {MyClass.class_var}")

# Test namespace and scope
obj = MyClass()
obj.show_vars()

print(f"\nAccessing class variable: {MyClass.class_var}")
print(f"Accessing through instance: {obj.class_var}")
