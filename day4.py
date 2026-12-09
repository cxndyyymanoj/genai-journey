class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name} is {self.age} years old."

ravi = Person("Ravi", 22)
priya = Person("Priya", 25)

print(ravi.describe())
print(priya.describe())
print(ravi.name)

class Book:
    def __init__(self, title, author,year):
        self.title = title
        self.author = author
        self.year = year

    def describe(self):
        return f"{self.title} by {self.author} ({self.year})"

generative_ai = Book("Generative AI", "Manojkumar D" , 2026)
second_book = Book("Python Basics", "Someone", 2020)

print(generative_ai.describe())
print(second_book.describe())