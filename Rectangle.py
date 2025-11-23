# Almalik El-Amin
# CIS261
# Rectangle 

class Rectangle:
    # TODO: Create constructor (__init__) to initialize height and width
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # TODO: Create method to calculate perimeter
    def calculate_perimeter(self):
        return 2 * (self.width + self.height)

    # TODO: Create method to calculate area
    def calculate_area(self):
        return self.width * self.height

    # TODO: Create method to print rectangle details
    def print_rectangle(self):
        print(f"Rectangle width: {self.width}")
        print(f"Rectangle height: {self.height}")
        print(f"Area: {self.calculate_area()}")
        print(f"Perimeter: {self.calculate_perimeter()}")


# Test your Rectangle class here
def main():
    # TODO: Create rectangle object(s)
    my_rectangle = Rectangle(5, 3)

    # TODO: Test all methods
    my_rectangle.print_rectangle()


if __name__ == "__main__":
    main()