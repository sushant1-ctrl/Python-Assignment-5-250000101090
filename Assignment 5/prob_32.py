# Question 32: Write a program to create a Matrix class

class Matrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = [[0 for _ in range(cols)] for _ in range(rows)]
    
    def set_value(self, row, col, value):
        self.data[row][col] = value
    
    def get_value(self, row, col):
        return self.data[row][col]
    
    def display(self):
        for row in self.data:
            print(" ".join(str(x) for x in row))
    
    def add(self, other):
        if self.rows == other.rows and self.cols == other.cols:
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result.set_value(i, j, self.data[i][j] + other.data[i][j])
            return result
        else:
            print("Matrices must have same dimensions")
            return None

# Test matrix class
mat1 = Matrix(2, 2)
mat1.set_value(0, 0, 1)
mat1.set_value(0, 1, 2)
mat1.set_value(1, 0, 3)
mat1.set_value(1, 1, 4)

mat2 = Matrix(2, 2)
mat2.set_value(0, 0, 5)
mat2.set_value(0, 1, 6)
mat2.set_value(1, 0, 7)
mat2.set_value(1, 1, 8)

print("Matrix 1:")
mat1.display()
print("\nMatrix 2:")
mat2.display()
print("\nSum:")
mat1.add(mat2).display()
