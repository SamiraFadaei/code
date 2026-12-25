alien_color = 'red'
if alien_color == 'green':
    print("You earned 5 points!")
elif alien_color == 'yellow':
    print("You earned 10 points!")
else:
    print("You earned 15 points!")

print("\n--- 5-6: Stages of Life ---")
age = 25
if age < 2:
    print("The person is a baby.")
elif age < 4:
    print("The person is a toddler.")
elif age < 13:
    print("The person is a kid.")
elif age < 20:
    print("The person is a teenager.")
elif age < 65:
    print("The person is an adult.")
else:
    print("The person is an elder.")

print("\n--- 5-7: Favorite Fruit ---")
favorite_fruits = ['apple', 'banana', 'cherry']

if 'banana' in favorite_fruits:
    print("You really like bananas!")
if 'apple' in favorite_fruits:
    print("You really like apples!")
if 'mango' in favorite_fruits:
    print("You really like mangoes!")
if 'cherry' in favorite_fruits:
    print("You really like cherries!")
if 'grape' in favorite_fruits:
    print("You really like grapes!")

# 5-8
print("--- 5-8: Hello Admin ---")
usernames = ['admin', 'jaden', 'sara', 'mike', 'lily']
for username in usernames:
    if username == 'admin':
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {username.title()}, thank you for logging in again.")

# 5-9
print("\n--- 5-9: No Users ---")
usernames = []

if usernames:
    for username in usernames:
        if username == 'admin':
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {username.title()}, thank you for logging in again.")
else:
    print("We need to find some users!")

# 5-10
print("\n--- 5-10: Checking Usernames ---")
current_users = ['admin', 'Jaden', 'Sara', 'Mike', 'Lily']
new_users = ['jaden', 'MIKE', 'ali', 'reza', 'sara']

current_users_lower = [user.lower() for user in current_users]

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"Sorry, {new_user} is already taken. Please enter a new username.")
    else:
        print(f"Great, {new_user} is still available.")

# 5-11
print("\n--- 5-11: Ordinal Numbers ---")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for number in numbers:
    if number == 1:
        print(f"{number}st")
    elif number == 2:
        print(f"{number}nd")
    elif number == 3:
        print(f"{number}rd")
    else:
        print(f"{number}th")