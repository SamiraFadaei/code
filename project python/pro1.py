# 1) Names
names = ["Ali", "Sara", "Reza"]
print(names[0])
print(names[1])
print(names[2])


# 2) Greetings
names = ["Ali", "Sara", "Reza"]
print(f"Hello {names[0]}, how are you?")
print(f"Hello {names[1]}, how are you?")
print(f"Hello {names[2]}, how are you?")


# 3) Your Own List
vehicles = ["Honda motorcycle", "Toyota car", "Tesla"]
print(f"I would like to own a {vehicles[0]}.")
print(f"I would like to own a {vehicles[1]}.")
print(f"I would like to own a {vehicles[2]}.")


# 4) Guest List
guests = ["Ali", "Sara", "Reza"]
print(f"Dear {guests[0]}, I invite you to dinner.")
print(f"Dear {guests[1]}, I invite you to dinner.")
print(f"Dear {guests[2]}, I invite you to dinner.")


# 5) Changing Guest List
guests = ["Ali", "Sara", "Reza"]
print(f"{guests[1]} can't make it to dinner.")
guests[1] = "Maryam"

print(f"Dear {guests[0]}, I invite you to dinner.")
print(f"Dear {guests[1]}, I invite you to dinner.")
print(f"Dear {guests[2]}, I invite you to dinner.")


# 6) More Guests
guests = ["Ali", "Maryam", "Reza"]
print("I found a bigger dinner table!")

guests.insert(0, "John")
guests.insert(2, "David")
guests.append("Sara")

for guest in guests:
    print(f"Dear {guest}, I invite you to dinner.")


# 7) Shrinking Guest List
guests = ["John", "Ali", "Maryam", "David", "Reza", "Sara"]
print("I can invite only two people for dinner.")

while len(guests) > 2:
    removed_guest = guests.pop()
    print(f"Sorry {removed_guest}, I can't invite you.")

for guest in guests:
    print(f"{guest}, you are still invited!")

del guests[0]
del guests[0]

print(guests)


# 8) Seeing the World
places = ["Tokyo", "Paris", "London", "Dubai", "New York"]

print(places)
print(sorted(places))
print(places)

print(sorted(places, reverse=True))
print(places)

places.reverse()
print(places)

places.reverse()
print(places)

places.sort()
print(places)

places.sort(reverse=True)
print(places)


# 9) Dinner Guests
guests = ["Ali", "Sara", "Reza"]
print(f"I am inviting {len(guests)} people to dinner.")


# 10) Every Function
countries = ["Iran", "Japan", "France"]

countries.append("Canada")
countries.insert(1, "Italy")

print(countries)

countries.pop()
countries.remove("Iran")

print(countries)

del countries[0]

countries.append("Germany")

print(sorted(countries))
print(countries)

countries.reverse()
print(countries)

countries.sort()
print(countries)

print(len(countries))


# 11) Intentional Error
names = ["Ali", "Sara", "Reza"]

# این خطا میده
#print(names[5])

print(names[2])


# 12) Negative Indexing
colors = [
    "#FF0000",
    "#00FF00",
    "#0000FF",
    "#FFFF00",
    "#FF00FF",
    "#00FFFF"
]

print(colors[2])
print(colors[-1])


# 13) The Update Trap
brands = ["Samsung", "Google", "Microsoft", "Sony"]

print(brands)

brands[1] = "Apple"

print(brands)


# 14) Incremental Growth
hardware_inventory = []

hardware_inventory.append("GPU")
hardware_inventory.append("CPU")
hardware_inventory.append("RAM")

print(hardware_inventory)
print(len(hardware_inventory))


# 15) String to List Metrics
first_name = ["A", "l", "i"]
last_name = ["R", "a", "h", "i", "m", "i"]

if len(first_name) > len(last_name):
    print("First name list has more elements.")
elif len(first_name) < len(last_name):
    print("Last name list has more elements.")
else:
    print("Both lists have the same number of elements.")


# 16) Extreme Values Lookup
prices = [19.99, 5.50, 102.00, 45.00]

sorted_prices = sorted(prices)

print("Cheapest:", sorted_prices[0])
print("Most expensive:", sorted_prices[-1])

print(prices)


# 17) Duplicate Remove
cities = ["London", "Paris", "London", "Tokyo"]

cities.remove("London")

print(cities)


# 18) Data Capture vs Destruction
tasks = ["Study", "Exercise", "Shopping", "Cooking"]

finished_task = tasks.pop()

print(f"I finished: {finished_task}")

del tasks[0]

print(tasks)


# 19) Middle Splice
movies = ["Avatar", "Titanic", "Inception", "Interstellar"]

movies.insert(2, "The Matrix")

print(movies)
# 20) Reverse Engineering
recipe = [
    "Prepare ingredients",
    "Mix ingredients",
    "Cook the food",
    "Serve the food"
]

recipe.reverse()

print(recipe)


# 21) Dynamic Ending Lookup
numbers = [10, 20, 30, 40, 50]

print(numbers[len(numbers) - 1])


# 22) Case Sensitivity Sort
fruits = ["banana", "Apple", "cherry", "Dates"]

fruits.sort()
print(fruits)

fruits.sort(key=str.lower)
print(fruits)


# 23) Queue Swap
queue = ["Ali", "Sara", "Reza"]

queue.append("Maryam")
queue.pop(0)

print(queue)


# 24) Inventory Depletion Loop
stock = ["Laptop", "Mouse", "Keyboard"]

while len(stock) > 0:
    item = stock.pop()
    print(f"{item} was sold.")

print("Inventory is empty.")


# 25) Alphabetical Reset
books = ["Harry Potter", "Dune", "1984", "The Hobbit", "It"]

backup = books.copy()

books.sort()

print(books)
print(backup)


# 26) Dynamic Sandwich
sandwich = ["Bread", "Bread"]

sandwich.insert(1, "Cheese")

print(sandwich)


# 27) Negative Out-Of-Bounds
items = ["A", "B", "C"]

# این خط عمداً خطا می‌دهد:
# print(items[-5])


# 28) Mathematical Proof
numbers = [10, 20, 30, 40, 50]

print(numbers[-len(numbers)])
print(numbers[0])
print(numbers[-len(numbers)] == numbers[0])


# 29) Leaderboard Extractions
scores = [450, 1200, 900, 310]

scores.sort(reverse=True)

high_score = scores.pop(0)

print(f"Congratulations! Your high score is {high_score}.")
print(scores)


# 30) List of Lists
nested = [1, 2, [3, 4]]

print(nested[2][0])