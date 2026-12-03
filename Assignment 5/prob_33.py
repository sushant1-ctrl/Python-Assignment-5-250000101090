# Question 33: Write a program to demonstrate method resolution order (MRO)

class A:
    def show(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(A):
    def show(self):
        print("Class C")

class D(B, C):
    pass

# Test MRO
obj = D()
obj.show()
print(f"\nMethod Resolution Order: {D.__mro__}")
print(f"MRO (readable): {[cls.__name__ for cls in D.__mro__]}")
