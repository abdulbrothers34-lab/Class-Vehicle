#Write a program to create a class Vehicle and perform the following tasks
# 1. Create an __init__ method with arguments - max_speed and mileage
#  2. Create an object of class Vehicle and pass the maximum speed and mileage of the car
#  3. Print the values of max_speed and mileage by using the object
class Vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
    def display(self):
        print(self.max_speed)
        print(self.mileage)
c = Vehicle(50,"40 km")
c.display()
