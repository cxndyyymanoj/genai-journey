def square(n):
    return n*n
print(square(5)) 

def is_even(n):
    return n % 2 == 0
print(is_even(10))
print(is_even(11))

book = {
    "title":"Generative AI",
    "author":"Manojkumar D",
    "year":2026
}
for key,value in book.items():
    print(key, "->", value)

def describe(person):
    return f"{person['name']} is {person['age']} years old."

print(describe({"name":"Alice", "age":30}))

people = [
    {"name": "Ravi", "age": 22},
    {"name": "Priya", "age": 25},
    {"name": "Manoj", "age": 22},
]

for p in people:
    print(describe(p))