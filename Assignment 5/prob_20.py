# Question 20: Write a program to create a Date class

class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year
    
    def display(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"
    
    def is_leap_year(self):
        return (self.year % 4 == 0 and self.year % 100 != 0) or (self.year % 400 == 0)
    
    def __str__(self):
        return self.display()

# Test date class
date1 = Date(15, 8, 2024)
date2 = Date(29, 2, 2024)

print(f"Date 1: {date1}")
print(f"Is {date1.year} a leap year? {date1.is_leap_year()}")
print(f"Date 2: {date2}")
print(f"Is {date2.year} a leap year? {date2.is_leap_year()}")
