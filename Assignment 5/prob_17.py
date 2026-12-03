# Question 17: Write a program to demonstrate multiple inheritance

class Father:
    def show_father(self):
        print("Father's trait")

class Mother:
    def show_mother(self):
        print("Mother's trait")

class Child(Father, Mother):
    def show_child(self):
        print("Child's trait")

# Test multiple inheritance
child = Child()
child.show_father()
child.show_mother()
child.show_child()
