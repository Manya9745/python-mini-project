class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        try:
            return sum(self.marks) / len(self.marks)
        except ZeroDivisionError:
            return "No marks available"

# Example usage
s1 = Student("Varun", [80, 75, 90])
print("Name:", s1.name)
print("Average:", s1.average())
