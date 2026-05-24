class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)
# Example usage:
r1 = Rectangle(5, 3)
print("Chu vi r1:", r1.perimeter())
print("Dien tich r1:", r1.area())
r2 = Rectangle(10, 4)
print("Chu vi r2:", r2.perimeter())
print("Dien tich r2:", r2.area())

if r1.area() > r2.area():
    print("Hinh chu nhat r1 co dien tich lon hon hinh chu nhat r2.")   
elif r1.area() < r2.area():
    print("Hinh chu nhat r2 co dien tich lon hon hinh chu nhat r1.")
else:
    print("Hinh chu nhat r1 va r2 co dien tich bang nhau.")

