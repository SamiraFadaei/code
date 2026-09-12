# Exercise 1
friends = ["Ahmad", "Hadi", "Farid", "Hamed"]
print(friends)
print(friends[0])
print(friends[2])
print(friends[-1])

# Exercise 2
cities = ["Kabul", "Herat", "Bamyan", "Mazar-e-Sharif", "Kandahar"]
print(cities[0])
print(cities[1])
print(cities[-1])

# Exercise 3
foods = ["Kebab", "Pulao", "Mantu", "Ash", "Shir Berenj", "Qabili"]
print(foods)
print(foods[0])
print(foods[2])
print(foods[-1])

# Exercise 4
books = ["Book 1", "Book 2", "Book 3", "Book 4", "Book 5"]
print(books[0])
print(books[1])
print(books[3])
print(books[-1])

# Exercise 5
students = ["Ahmad", "Maryam", "Farid", "Hamed", "Fereshteh"]
students[2] = "Balal"
print(students)

# Exercise 6
cities = ["Kabul", "Herat", "Bamyan", "Kandahar", "Mazar"]
cities[1] = "Faryab"
cities[3] = "Balkh"
print(cities)

# Exercise 7
names = ["Ahmad", "Ali", "Farid", "Samira"]
names[-1] = "Narges"
print(names)

# Exercise 8
friends = ["Ahmad", "Farid", "Hamed"]
friends.append("Maryam")
friends.append("Hadi")
print(friends)

# Exercise 9
shopping_list = ["Bread", "Milk", "Rice", "Tea"]
shopping_list.append("Oil")
shopping_list.append("Salt")
shopping_list.append("Sugar")
print(shopping_list)

# Exercise 10
students = ["Ahmad", "Farid", "Hamed"]
students.insert(0, "Narges")
students.insert(2, "Maryam")
print(students)

# Exercise 11
team = ["Ali", "Ahmad", "Hamed", "Farid"]
team.append("Reza")
team.insert(0, "Karim")
print(team)

# Exercise 12
students = ["Ahmad", "Maryam", "Farid", "Hadi", "Hamed"]
del students[2]
print(students)

# Exercise 13
friends = ["Ahmad", "Maryam", "Farid", "Hamed"]
removed_friend = friends.pop()
print(removed_friend)
print(friends)

# Exercise 14
students = ["Ahmad", "Maryam", "Farid", "Ali", "Hamed"]
removed_student = students.pop(2)
print(removed_student)
print(students)

# Exercise 15
friends = ["Ahmad", "Maryam", "Farid", "Hadi", "Hamed"]
friends.remove("Farid")
print(friends)

# Exercise 16
students1 = ["Ahmad", "Maryam", "Farid", "Hamed", "Balal"]
students2 = ["Ahmad", "Maryam", "Farid", "Hamed", "Balal"]
students3 = ["Ahmad", "Maryam", "Farid", "Hamed", "Balal"]
del students1[2]
print("With del:", students1)
students2.pop(2)
print("With pop():", students2)
students3.remove("Farid")
print("With remove():", students3)

# Exercise 17
names = ["Narges", "Ahmad", "Farid", "Maryam", "Hamed"]
names.sort()
print(names)

# Exercise 18
students = ["Ahmad", "Maryam", "Farid", "Hamed", "Narges"]
students.sort(reverse=True)
print(students)

# Exercise 19
cities = ["Kabul", "Herat", "Bamyan", "Kandahar", "Mazar-e-Sharif"]
print("Sorted version:", sorted(cities))
print("Original list:", cities)
cities.sort()
print("After sort():", cities)

# Exercise 20
scores = [85, 67, 92, 74, 90, 58, 79]
print("Original list:", scores)
scores.sort()
print("Ascending:", scores)
scores.sort(reverse=True)
print("Descending:", scores)

# Exercise 21
students = ["Ahmad", "Maryam", "Farid", "Hamed", "Hadi"]
students.reverse()
print(students)

# Exercise 22
students = ["Ahmad", "Maryam", "Farid", "Hamed", "Hadi", "Narges", "Ali", "Samira"]
print(len(students))

# Exercise 23
cities = ["Kabul", "Herat", "Bamyan", "Mazar", "Kandahar", "Balkh", "Faryab", "Takhar", "Badakhshan", "Ghazni"]
print("First city (index):", cities[0])
print("Last city (negative index):", cities[-1])
print("Last city (len):", cities[len(cities)-1])

# Exercise 24
students = ["Ahmad", "Maryam", "Farid", "Hamed", "Hadi", "Narges", "Ali"]
for student in students:
    print(student)

# Exercise 25
friends = ["Ahmad", "Maryam", "Ali", "Farid"]
for friend in friends:
    print(f"Hello {friend}, welcome!")

# Exercise 26
foods = ["Kebab", "Pulao", "Mantu", "Ash", "Shir Berenj", "Qabili"]
for food in foods:
    print(f"I like {food}")

# Exercise 27
numbers = list(range(1, 21))
print("List:", numbers)
print("Count:", len(numbers))
numbers.sort(reverse=True)
print("Descending:", numbers)

# Exercise 28
numbers = list(range(5, 45, 5))
for num in numbers:
    print(num)

# Exercise 29
scores = [78, 92, 65, 88, 95, 71]
print("1. List:", scores)
print("2. First score:", scores[0])
print("3. Last score:", scores[-1])
scores[1] = 100
print("4. After changing second score:", scores)
scores.append(85)
print("5. After append:", scores)
scores.insert(0, 70)
print("6. After insert at beginning:", scores)
removed_score = scores.pop()
print("7. Removed score:", removed_score)
print("   List after pop:", scores)
scores.sort()
print("8. Sorted:", scores)
scores.reverse()
print("9. Reversed:", scores)
print("10. Number of scores:", len(scores))
print("11. All scores with for:")
for score in scores:
    print(score)

# Exercise 30
students = ["Ahmad", "Maryam", "Farid", "Hadi", "Hamed", "Fereshteh"]
print("=" * 50)
print("Step 1 - Display Information")
print("=" * 50)
print("1. Full list:", students)
print("2. First student:", students[0])
print("3. Last student (negative index):", students[-1])
print("4. Number of students:", len(students))
print("\n" + "=" * 50)
print("Step 2 - Adding")
print("=" * 50)
students.append("Balal")
print("5. After append Balal:", students)
students.insert(0, "Samira")
print("6. After insert Samira at beginning:", students)
students.insert(3, "Wahid")
print("7. After insert Wahid at position 4:", students)
print("\n" + "=" * 50)
print("Step 3 - Changing")
print("=" * 50)
students[2] = "Karim"
print("8. Changed third student to Karim:", students)
students[-1] = "Jamshid"
print("9. Changed last student using negative index:", students)
print("\n" + "=" * 50)
print("Step 4 - Removing")
print("=" * 50)
del students[4]
print("10. After del:", students)
removed_student = students.pop()
print("11. Removed with pop - name:", removed_student)
print("    List after pop:", students)
students.remove("Farid")
print("12. After removing Farid:", students)
print("\n" + "=" * 50)
print("Step 5 - Sorting")
print("=" * 50)
print("13. Sorted with sorted():", sorted(students))
students.sort()
print("14. After sort():", students)
students.sort(reverse=True)
print("15. After sort(reverse=True):", students)
students.reverse()
print("16. After reverse():", students)
print("\n" + "=" * 50)
print("Step 6 - Iteration")
print("=" * 50)
print("17. Iterating with for:")
for student in students:
    print(f"   {student}")
print("\n" + "=" * 50)
print("Step 7 - Numeric List")
print("=" * 50)
scores = [78, 91, 65, 84, 73, 95]
print("18. Scores:", scores)
print("19. First score:", scores[0], "- Last score:", scores[-1])
scores[2] = 100
print("20. After changing third score:", scores)
scores.append(88)
print("21. After append:", scores)
removed_score = scores.pop()
print("22. Removed score:", removed_score)
print("    Scores after pop:", scores)
scores.sort()
print("23. Sorted:", scores)
scores.sort(reverse=True)
print("24. Descending:", scores)
print("25. Number of scores:", len(scores))
print("26. Iterating scores:")
for score in scores:
    print(f"   {score}")
print("\n" + "=" * 50)
print("Step 8 - Math Operations")
print("=" * 50)
total = scores[0] + scores[1] + scores[2]
print("27. Sum of first three scores:", total)
average = total / 3
print("28. Average of first three scores:", average)
message = f"Number of students: {len(students)}\nAverage score: {average:.2f}"
print("29. Message:", message)
print("\n" + "=" * 50)
print("Class Report")
print("=" * 50)
print(f"Number of students: {len(students)}")
print(f"Average score: {average:.2f}")
print("Student list:")
for student in students:
    print(student)
