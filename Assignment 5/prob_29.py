# Question 29: Write a program to demonstrate multilevel inheritance

class GrandParent:
    def show_grandparent(self):
        print("GrandParent's method")

class Parent(GrandParent):
    def show_parent(self):
        print("Parent's method")

class Child(Parent):
    def show_child(self):
        print("Child's method")

# Test multilevel inheritance
child = Child()
child.show_grandparent()
child.show_parent()
child.show_child()
