# Exercise 5-1
age = 20

if age >= 18:
    print("The person is 18 or older")
else:
    print("The person is under 18")


# Exercise 5-2
name = "Ahmad"

if name == "Ahmad":
    print("The name is Ahmad")
else:
    print("The name is not Ahmad")


# Exercise 5-3
university = "Kabul University Polytechnic"

if university == "Kabul University Polytechnic":
    print("The university is Kabul University Polytechnic")
else:
    print("The university is different")


# Exercise 5-4
language = "Python"

if language == "Python":
    print("The language is Python")

if language != "Java":
    print("The language is not Java")


# Exercise 5-5
price = 800

if price < 1000:
    print("The price is less than 1000 Afghanis")
else:
    print("The price is 1000 Afghanis or more")


# Exercise 5-6
price1 = 1500
price2 = 1000

if price1 == price2:
    print("The prices are equal")

if price1 > price2:
    print("The first price is greater")

if price1 < price2:
    print("The first price is smaller")

if price1 != price2:
    print("The prices are not equal")


# Exercise 5-7
money = 2000
price = 1500

if money >= price:
    print("You have enough money")
else:
    print("You do not have enough money")


# Exercise 5-8
money = 100
fare = 70

if money >= fare:
    print("You can pay the fare")
else:
    print("You cannot pay the fare")


# Exercise 5-9
score = 60

if score >= 55:
    print("You passed")
else:
    print("You failed")


# Exercise 5-10
score = 75

if score < 40:
    print("Very Low")
elif score <= 54:
    print("Low")
elif score <= 69:
    print("Medium")
elif score <= 84:
    print("Good")
else:
    print("Excellent")


# Exercise 5-11
bread_price = 10

if bread_price <= 10:
    print("Normal bread")
else:
    print("Expensive bread")


# Exercise 5-12
price = 300

if price < 100:
    print("Cheap")
elif price <= 500:
    print("Moderate")
else:
    print("Expensive")


# Exercise 5-13
price = 1500
money = 2000
member = True

if member and money >= price:
    print("Discount available")
else:
    print("Discount not available")


# Exercise 5-14
member = False
purchase = 2500

if member or purchase >= 2000:
    print("Discount approved")
else:
    print("Discount not approved")


# Exercise 5-15
available = True
money = 2000
price = 1500

if available and money >= price:
    print("Purchase is possible")
else:
    print("Purchase is not possible")


# Exercise 5-16
age = 20
card = "valid"

if age >= 18 and card == "valid":
    print("Entry allowed")
else:
    print("Entry denied")


# Exercise 5-17
vehicle = "taxi"

if vehicle == "taxi":
    print("You selected a taxi")
elif vehicle == "bus":
    print("You selected a bus")
elif vehicle == "car":
    print("You selected a car")
elif vehicle == "motorcycle":
    print("You selected a motorcycle")
else:
    print("Unknown vehicle")


# Exercise 5-18
customer = "student"

if customer == "student":
    print("Student customer")
elif customer == "teacher":
    print("Teacher customer")
elif customer == "employee":
    print("Employee customer")
elif customer == "guest":
    print("Guest customer")
else:
    print("Unknown customer")


# Exercise 5-19
cities = ["Kabul", "Herat", "Kandahar", "Mazar"]

if "Kabul" in cities:
    print("Kabul is in the list")

if "Herat" not in cities:
    print("Herat is not in the list")


# Exercise 5-20
provinces = ["Kabul", "Herat", "Balkh", "Kandahar"]

province = "Herat"

if province in provinces:
    print("The province exists")
else:
    print("The province does not exist")


# Exercise 5-21
items = ["rice", "flour", "oil", "sugar", "tea"]

selected_item = "rice"

if selected_item in items:
    print("Item is available")
else:
    print("Item is not available")


# Exercise 5-22
items = ["rice", "flour", "oil", "sugar", "tea"]

shopping_list = ["rice", "milk", "oil", "bread"]

for item in shopping_list:
    if item in items:
        print(item, "is available")
    else:
        print(item, "is not available")


# Exercise 5-23
items = ["rice", "flour", "oil", "sugar", "tea"]

for item in items:
    if item == "rice":
        print("Rice is a special item")
    else:
        print(item, "is a normal item")


# Exercise 5-24
shopping_list = ["rice", "oil", "sugar", "tea"]

if "rice" in shopping_list:
    print("Rice was purchased")

if "oil" in shopping_list:
    print("Oil was purchased")

if "flour" in shopping_list:
    print("Flour was purchased")

if "tea" in shopping_list:
    print("Tea was purchased")


# Exercise 5-25
list_shopping = []

if not list_shopping:
    print("Your shopping list is empty")

list_shopping.append("rice")
list_shopping.append("oil")
list_shopping.append("tea")

if not list_shopping:
    print("Your shopping list is empty")
else:
    print("Your shopping list is not empty")


# Exercise 5-26
forbidden = ["weapon", "drug", "explosive"]

item = "book"

if item not in forbidden:
    print("This item is allowed")
else:
    print("This item is forbidden")


# Exercise 5-27
registered_users = ["Ahmad", "Ali", "Sara", "Omid"]

new_username = "Reza"

if new_username not in registered_users:
    print("Username is available")
else:
    print("Username is already used")


# Exercise 5-28
allowed_users = ["Ahmad", "Ali", "Sara"]
forbidden_users = ["admin", "hacker"]

username = "Ahmad"

if username in allowed_users and username not in forbidden_users:
    print("Login allowed")
else:
    print("Login denied")


# Exercise 5-29
people = ["Ahmad", "Ali", "Sara", "Omid"]

for person in people:
    if person == "Ahmad" or person == "Sara":
        print(person, "is a special person")
    else:
        print(person, "is a normal person")


# Exercise 5-30
item_name = "rice"
item_price = 1500
customer_money = 2000
available = True
member = True

if item_name not in ["rice", "flour", "oil", "sugar", "tea"]:
    print("Item is not available")

elif not available:
    print("Item is out of stock")

elif customer_money < item_price:
    print("You do not have enough money")

elif member or item_price >= 2000:
    print("Discount is available")

else:
    print("No discount")

if available and customer_money >= item_price:
    print("Purchase confirmed")
else:
    print("Purchase not confirmed")
