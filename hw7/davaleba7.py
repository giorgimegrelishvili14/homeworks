# დავალება7.1

numbers = set(input("შეიყვანეთ მონაცემები: ").split())

print(numbers)

# დავალება7.2

numbers = input("შეიყვანეთ მონაცემები: ").split()

unique_data = frozenset(numbers)

print(unique_data)

# დავალება7.3

set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

combined_set = set1.union(set2)

result = tuple(combined_set)

print(result)

# დავალება7.4

numbers = tuple(input("შეიყვანეთ რიცხვები: ").split())

unique_numbers = set(numbers)

result = list(unique_numbers)

print(result)

# დავალება7.5

xalxi = [("Gega", 24), ("Gaga", 21), ("Goga", 19), ("Giga", 27), ("Gagi", 11)]

for name, age in xalxi:
    print(f"Name: {name}, Age: {age}")

# დავალება7.6

users1 = ["Irakli", "Giorgi", "Nona", "Oto"]
users2 = ["Kato", "Levani", "Nino", "Dato", "Irakli", "Nemo"]

set1 = set(users1)
set2 = set(users2)

common = set1.intersection(set2)

print(common)