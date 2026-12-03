# Question 13: Write a program to create a Time class

class Time:
    def __init__(self, hours=0, minutes=0, seconds=0):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    
    def display(self):
        print(f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}")
    
    def add_time(self, other):
        total_seconds = (self.hours * 3600 + self.minutes * 60 + self.seconds +
                        other.hours * 3600 + other.minutes * 60 + other.seconds)
        
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        return Time(hours, minutes, seconds)

# Test time class
time1 = Time(2, 30, 45)
time2 = Time(1, 45, 30)

print("Time 1: ", end="")
time1.display()
print("Time 2: ", end="")
time2.display()
print("Sum: ", end="")
time1.add_time(time2).display()
