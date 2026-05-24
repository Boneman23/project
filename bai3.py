class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Employee(Person):
    def __init__(self, name, age, salary, position):
        super().__init__(name, age)
        self.salary = salary
        self.position = position
    
    def show_info(self):
        super().show_info()
        print(f"Salary: {self.salary}, Position: {self.position}")

# Example usage
e1 = Employee("Alice", 30, 50000, "Software Engineer")
e1.show_info()
e2 = Employee("Bob", 40, 60000, "Project Manager")
e2.show_info()