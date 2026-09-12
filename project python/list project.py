print("="*20,"project 1","="*20)
first_name = "samira"
last_name = "fadaei"
student_id = 4004015
university = "python university"
magor = "computer science"
semester = 8
print("First Name :", first_name)
print("Last Name :", last_name)
print("student_Id :", student_id)
print("University :", university)
print("Magor:", magor)
print("Semester :", semester)
#2
courses = ['python','math','physics','ai']
#3
scores = [85,90,100,78,88,95,80]
#4
highest_score = max(scores)
print("highest_score : ",highest_score)
lowestr_score = min(scores)
print("lower_score :",lowestr_score)
total_score = sum(scores)
print("total score :",total_score)
#5
score_differences = []
for i in range(1, len(scores)):
     score_differences.append(scores[i]-scores[i-1])
print(score_differences)
#6
first_three = courses[:3]
print(first_three)
#7
last_three = courses[-3:]
print(last_name)
#8
courses_copy = courses[:]
print(courses_copy)
#9
university_info = (university , magor , semester )
print("university_info :", university_info)
#10
squared_scores = [score**2 for score in scores]
print("squared score :" , squared_scores)

print("="*20,"project 2","="*20)
# Project 2 - Personal Movie Library

movies = [
    "Interstellar",
    "Inception",
    "The Matrix",
    "Titanic",
    "Avatar",
    "Gladiator",
    "The Dark Knight",
    "Forrest Gump",
    "The Godfather",
    "Joker",
    "Toy Story",
    "The Avengers"
]

years = [
    2014, 2010, 1999, 1997,
    2009, 2000, 2008, 1994,
    1972, 2019, 1995, 2012
]

ratings = [
    9.5, 9.0, 8.7, 7.9,
    8.0, 8.5, 9.0, 8.8,
    9.2, 8.4, 8.3, 8.0
]

#1. Print every movie
for movie in movies:
    print(movie)

# 2.Movie + year
print("\nMovies and Years:")
for i in range(len(movies)):
    print(movies[i], "-", years[i])

# 3.Movie + rating
print("\nMovies and Ratings:")
for i in range(len(movies)):
    print(movies[i], "-", ratings[i])

#4. First five
print("\nFirst Five Movies:")
print(movies[:5])

#5. Last five
print("\nLast Five Movies:")
print(movies[-5:])

# 6.Copy and add movies
movies_copy = movies[:]
print(movies)
print(movies_copy)
#7
movies_copy.append("Dune")
movies_copy.append("Oppenheimer")
print(movies_copy)
# 8.Reverse
movies_copy.reverse()
print("\nReversed Copy:")
print(movies_copy)

# 9.Sort years
sorted_years = years[:]
sorted_years.sort()
print("\nSorted Years:")
print(sorted_years)

#10. Oldest and newest
print("Oldest Year:", min(years))
#11
print("Newest Year:", max(years))
#12. Sum ratings
print("Total Ratings:", sum(ratings))

# 13.Rating x 10
rating_x10 = [rating * 10 for rating in ratings]
print("Rating x 10:", rating_x10)

#14. Favorite movie tuple
favorite_movie = (movies[4], years[4],ratings[4])
print("Favorite Movie:", favorite_movie)
# Project 3 - Fitness Progress Tracker
print("="*20,"project 3","="*20)

exercise_minutes = [
    30, 45, 20, 60, 35,
    40, 50, 25, 45, 30,
    55, 20, 40, 35, 60,
    45, 30, 25, 50, 40,
    35, 45, 55, 30, 20,
    40, 50, 35, 60, 45
]

# Day numbers
days = list(range(1, 31))

# Print every day
for i in range(len(exercise_minutes)):
    print(
        f"Day {days[i]}: "
        f"{exercise_minutes[i]} minutes"
    )

# Statistics
total = sum(exercise_minutes)
shortest = min(exercise_minutes)
longest = max(exercise_minutes)
average = total / len(exercise_minutes)

print("\nTotal:", total)
print("Shortest:", shortest)
print("Longest:", longest)
print("Average:", average)

# First seven
first_seven = exercise_minutes[:7]
print("First Seven Days:", first_seven)

# Last seven
last_seven = exercise_minutes[-7:]
print("Last Seven Days:", last_seven)

# Copy
exercise_copy = exercise_minutes[:]

# Doubled values
doubled = [minutes * 2 for minutes in exercise_minutes]
print("Doubled:", doubled)

# Fitness goal
fitness_goal = ("Running", 30, "minutes")
print("Fitness Goal:", fitness_goal)

# Challenge: difference from 30
differences = [
    minutes - 30
    for minutes in exercise_minutes
]

print("Difference From 30:", differences)
# Project 4 - Restaurant Menu
print("="*20,"project 4","="*20)
menu = [
    "Burger",
    "Pizza",
    "Pasta",
    "Chicken",
    "Salad",
    "Soup",
    "Steak",
    "Sandwich",
    "Fries",
    "Ice Cream"
]

prices = [
    5.5,
    8.0,
    7.5,
    9.0,
    4.5,
    3.5,
    12.0,
    6.0,
    3.0,
    4.0
]

# Complete menu
print("Complete Menu:")
for i in range(len(menu)):
    print(menu[i], "-", prices[i], "USD")

# Cheapest and expensive
print("\nCheapest Price:", min(prices))
print("Most Expensive Price:", max(prices))

# Total value
print("Total Menu Value:", sum(prices))

# First five
print("First Five:", menu[:5])

# Last three
print("Last Three:", menu[-3:])

# Copy
menu_copy = menu[:]

# Add two items
menu_copy.append("Pancakes")
menu_copy.append("Pasta Salad")

print("Updated Copy:", menu_copy)

# Sort prices
sorted_prices = prices[:]
sorted_prices.sort()

print("Sorted Prices:", sorted_prices)

# Reverse menu
reversed_menu = menu[:]
reversed_menu.reverse()

print("Reversed Menu:", reversed_menu)

# 10% discount
discounted_prices = [
    price * 0.90
    for price in prices
]

print("Discounted Prices:", discounted_prices)

# Restaurant tuple
restaurant_info = (
    "Python Cafe",
    "Kabul",
    2026
)

print("Restaurant Info:", restaurant_info)

# Tables 1-20
tables = list(range(1, 21))
print("Tables:", tables)
# Project 5 - Personal Budget Planner
print("="*20,"project 5","="*20)
food = [20, 15, 30, 25, 18]
transport = [10, 12, 8, 15, 10]
education = [50, 20, 30, 10, 25]
internet = [15, 15, 15, 15, 15]
entertainment = [20, 10, 25, 15, 30]

categories = {
    "Food": food,
    "Transport": transport,
    "Education": education,
    "Internet": internet,
    "Entertainment": entertainment
}

# Print expenses
for category, expenses in categories.items():
    print(category, ":", expenses)

# Total for each category
print("\nCategory Totals:")

for category, expenses in categories.items():
    print(category, "=", sum(expenses))

# Monthly total
monthly_total = sum(food) + sum(transport) + \
    sum(education) + sum(internet) + sum(entertainment)

print("\nMonthly Total:", monthly_total)

# Largest and smallest
for category, expenses in categories.items():
    print(
        category,
        "Largest:", max(expenses),
        "Smallest:", min(expenses)
    )

# Copy food
food_copy = food[:]

# Add new expenses
food_copy.append(22)
food_copy.append(17)

print("\nFood Copy:", food_copy)

# First three
print("First Three:", food[:3])

# Last three
print("Last Three:", food[-3:])

# Sort
sorted_food = food[:]
sorted_food.sort()

print("Sorted Food:", sorted_food)

# Double expenses
doubled_food = [expense * 2 for expense in food]
print("Doubled Food:", doubled_food)

# Weeks
weeks = list(range(1, 5))
print("Weeks:", weeks)

# Budget tuple
budget_info = ("September", 500, "USD")
print("Budget Info:", budget_info)

# Challenge
combined_food_transport = [
    food[i] + transport[i]
    for i in range(len(food))
]

print(
    "Food + Transport:",
    combined_food_transport
)
# Project 6 - Travel Planner
print("="*20,"project 6","="*20)
destinations = [
    "Tokyo",
    "Paris",
    "London",
    "Dubai",
    "Rome",
    "Istanbul",
    "New York",
    "Berlin",
    "Seoul",
    "Madrid"
]

costs = [
    2000, 1800, 1700, 1200, 1500,
    900, 2200, 1400, 1900, 1300
]

days = [
    10, 8, 7, 5, 6,
    5, 10, 7, 9, 6
]

# Print all destinations
for i in range(len(destinations)):
    print(
        destinations[i],
        "- Cost:", costs[i],
        "- Days:", days[i]
    )

# Total cost
print("\nTotal Cost:", sum(costs))

# Cheapest and expensive destination
cheapest_index = costs.index(min(costs))
expensive_index = costs.index(max(costs))

print(
    "Cheapest:",
    destinations[cheapest_index]
)

print(
    "Most Expensive:",
    destinations[expensive_index]
)

# Shortest and longest trip
shortest_index = days.index(min(days))
longest_index = days.index(max(days))

print(
    "Shortest Trip:",
    destinations[shortest_index]
)

print(
    "Longest Trip:",
    destinations[longest_index]
)

# Slicing
print("First Four:", destinations[:4])
print("Last Four:", destinations[-4:])

# Copy and add
destination_copy = destinations[:]
destination_copy.append("Barcelona")
destination_copy.append("Sydney")

print("Updated Copy:", destination_copy)

# Reverse
reversed_destinations = destinations[:]
reversed_destinations.reverse()

print("Reversed:", reversed_destinations)

# Sort costs
sorted_costs = costs[:]
sorted_costs.sort()

print("Sorted Costs:", sorted_costs)

# Costs x 1.1
increased_costs = [
    cost * 1.1
    for cost in costs
]

print("Costs x 1.1:", increased_costs)

# Trip numbers
trip_numbers = list(range(1, 11))
print("Trip Numbers:", trip_numbers)

# Dream trip
dream_trip = ("Tokyo", 10, 2000)
print("Dream Trip:", dream_trip)

# Challenge: cost per day
cost_per_day = [
    costs[i] / days[i]
    for i in range(len(costs))
]

print("Cost Per Day:", cost_per_day)
# Project 7 - Book Collection Manager

books = [
    "Python Crash Course",
    "Clean Code",
    "The Pragmatic Programmer",
    "Automate the Boring Stuff",
    "Fluent Python",
    "Effective Python",
    "Deep Learning",
    "Artificial Intelligence",
    "Algorithms",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Data Science Handbook",
    "Learning SQL",
    "Web Development"
]

years = [
    2023, 2008, 1999, 2015, 2022,
    2019, 2016, 2020, 2011, 2019,
    2021, 2018, 2017, 2020, 2022
]

pages = [
    560, 464, 352, 504, 1012,
    360, 775, 500, 720, 800,
    900, 600, 500, 400, 650
]

# Print every book
for i in range(len(books)):
    print(
        books[i],
        "- Year:", years[i],
        "- Pages:", pages[i]
    )

# Statistics
print("\nOldest Year:", min(years))
print("Newest Year:", max(years))
print("Shortest Book:", min(pages))
print("Longest Book:", max(pages))

total_pages = sum(pages)
average_pages = total_pages / len(pages)

print("Total Pages:", total_pages)
print("Average Pages:", average_pages)

# Slicing
print("First Five:", books[:5])
print("Last Five:", books[-5:])

# Copy
books_copy = books[:]

# Add three books
books_copy.append("The Python Handbook")
books_copy.append("Python Tricks")
books_copy.append("Think Python")

print("Updated Copy:", books_copy)

# Sort years
sorted_years = years[:]
sorted_years.sort()

print("Sorted Years:", sorted_years)

# Reverse books
reversed_books = books[:]
reversed_books.reverse()

print("Reversed Books:", reversed_books)

# Doubled pages
doubled_pages = [
    page * 2
    for page in pages
]

print("Doubled Pages:", doubled_pages)

# Reading sessions
sessions = list(range(1, 21))
print("Reading Sessions:", sessions)

# Book tuple
book = (
    "Python Crash Course",
    2023,
    560
)

print("Book Tuple:", book)

# Challenge
remaining_pages = [
    page - 50
    for page in pages
]

print("Pages Remaining After 50:", remaining_pages)
# Project 8 - Sports Season Analyzer
print("="*15,"project 8","="*15)
scores = [
    2, 1, 3, 0, 2,
    4, 1, 1, 3, 2,
    0, 2, 3, 1, 4,
    2, 1, 3, 2, 5
]

spectators = [
    1200, 1500, 1100, 1800, 2000,
    2200, 1700, 1600, 2500, 2300,
    1400, 1900, 2100, 1800, 2700,
    2400, 2000, 2600, 2800, 3000
]

# Print every match
for i in range(len(scores)):
    print(
        f"Match {i + 1}: "
        f"Score = {scores[i]}, "
        f"Spectators = {spectators[i]}"
    )

# Score statistics
print("\nHighest Score:", max(scores))
print("Lowest Score:", min(scores))
print("Total Goals:", sum(scores))
print("Average Score:", sum(scores) / len(scores))

# First and last five
print("First Five Matches:", scores[:5])
print("Last Five Matches:", scores[-5:])

# Copy
scores_copy = scores[:]
scores_copy.append(3)
scores_copy.append(2)

print("Scores Copy:", scores_copy)

# Sort
sorted_scores = scores[:]
sorted_scores.sort()

print("Sorted Scores:", sorted_scores)

# Reverse
reversed_scores = scores[:]
reversed_scores.reverse()

print("Reversed Scores:", reversed_scores)

# Squares
squared_scores = [
    score ** 2
    for score in scores
]

print("Squared Scores:", squared_scores)

# Spectator statistics
print("Total Spectators:", sum(spectators))
print("Highest Attendance:", max(spectators))
print("Lowest Attendance:", min(spectators))

# Team tuple
team_info = (
    "Python FC",
    2026,
    "Kabul"
)

print("Team Info:", team_info)

# Challenge
score_differences = [
    scores[i] - scores[i - 1]
    for i in range(1, len(scores))
]

print(
    "Score Differences Between Matches:",
    score_differences
)
# Project 9 - Electricity Usage Analyzer
print("="*20,"project 9","="*20)
usage = [
    12, 15, 10, 18, 20,
    14, 16, 11, 13, 19,
    17, 15, 21, 18, 12,
    14, 20, 16, 13, 22,
    19, 17, 15, 23, 18,
    14, 20, 16, 21, 19
]

price_per_kwh = 0.20

# Estimated daily costs
daily_cost = [
    value * price_per_kwh
    for value in usage
]

# Generate days
days = range(1, 31)

# Print usage and cost
for day, value, cost in zip(days, usage, daily_cost):
    print(
        f"Day {day}: "
        f"{value} kWh - "
        f"${cost:.2f}"
    )

# Statistics
total_usage = sum(usage)
total_cost = sum(daily_cost)

print("\nTotal Consumption:", total_usage, "kWh")
print("Total Cost: $", round(total_cost, 2))

print("Highest Usage:", max(usage))
print("Lowest Usage:", min(usage))

print("Highest Cost:", max(daily_cost))
print("Lowest Cost:", min(daily_cost))

average_usage = sum(usage) / len(usage)

print("Average Consumption:", average_usage)

# First seven
print("First Seven:", usage[:7])

# Last seven
print("Last Seven:", usage[-7:])

# Copy
usage_copy = usage[:]

# Add new values
usage_copy.append(25)
usage_copy.append(18)

print("Updated Copy:", usage_copy)

# Sort
sorted_usage = usage[:]
sorted_usage.sort()

print("Sorted Usage:", sorted_usage)

# Reverse
reversed_usage = usage[:]
reversed_usage.reverse()

print("Reversed Usage:", reversed_usage)

# Double
doubled_usage = [
    value * 2
    for value in usage
]

print("Doubled Usage:", doubled_usage)

# Electricity information
electricity_info = (
    "September",
    30,
    "kWh"
)

print("Electricity Info:", electricity_info)

# Challenge
estimated_costs = [
    value * price_per_kwh
    for value in usage
]

print("Estimated Costs:", estimated_costs)
# Project 10 - Personal Learning Dashboard
print("="*20,"project 10","="*20)
# ========================================
# Part 1 - Student Profile
# ========================================

student_name = "Alex"
university = "Python University"
major = "Computer Science"
semester = 6
learning_goal = "Become a Python Developer"

print("Student Profile")
print("Name:", student_name)
print("University:", university)
print("Major:", major)
print("Semester:", semester)
print("Goal:", learning_goal)


# ========================================
# Part 2 - Subjects
# ========================================

subjects = [
    "Python",
    "Networking",
    "Algorithms",
    "Database",
    "English"
]

print("\nSubjects:")

for subject in subjects:
    print(subject)

print("First Three:", subjects[:3])
print("Last Two:", subjects[-2:])

subjects_copy = subjects[:]
subjects_copy.append("AI")
subjects_copy.append("Web Development")

subjects_copy.reverse()

print("Updated Subjects:", subjects_copy)


# ========================================
# Part 3 - Study Hours
# ========================================

study_hours = [
    2, 3, 1, 4, 2,
    3, 5, 2, 4, 3
]

print("\nStudy Sessions:")

for i in range(len(study_hours)):
    print(
        f"Session {i + 1}: "
        f"{study_hours[i]} hours"
    )

total_hours = sum(study_hours)
shortest_session = min(study_hours)
longest_session = max(study_hours)
average_session = total_hours / len(study_hours)

print("Total Hours:", total_hours)
print("Shortest Session:", shortest_session)
print("Longest Session:", longest_session)
print("Average Session:", average_session)

doubled_hours = [
    hours * 2
    for hours in study_hours
]

print("Doubled Hours:", doubled_hours)


# ========================================
# Part 4 - Quiz Scores
# ========================================

quiz_scores = [
    80, 75, 92, 88, 95,
    85, 90, 78, 94, 87
]

print("\nQuiz Scores:")

for score in quiz_scores:
    print(score)

print("Highest:", max(quiz_scores))
print("Lowest:", min(quiz_scores))
print("Total:", sum(quiz_scores))
print(
    "Average:",
    sum(quiz_scores) / len(quiz_scores)
)

sorted_scores = quiz_scores[:]
sorted_scores.sort()

print("Sorted Scores:", sorted_scores)

reversed_scores = quiz_scores[:]
reversed_scores.reverse()

print("Reversed Scores:", reversed_scores)

print("First Three Scores:", quiz_scores[:3])
print("Last Three Scores:", quiz_scores[-3:])


# ========================================
# Part 5 - Numerical Lists
# ========================================

numbers_1_to_30 = list(range(1, 31))

# Squares using comprehension
squares = [number ** 2 for number in numbers_1_to_30]
# Cubes of 1-10
cubes = [number**3 for number in range(1, 11)]

# Even numbers
even_numbers = list(range(2, 31, 2))

# Odd numbers
odd_numbers = list(range(1, 30, 2))

# Multiples of 5
multiples_of_5 = list(range(5, 51, 5))

print("\nNumbers 1-30:", numbers_1_to_30)
print("Squares:", squares)
print("Cubes:", cubes)
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)
print("Multiples of 5:", multiples_of_5)

# Normal for loop
squares_with_loop = []

for number in range(1, 31):
    squares_with_loop.append(number ** 2)

print("Squares With Loop:", squares_with_loop)


# ========================================
# Part 6 - Learning Progress
# ========================================

topics = [
    "Variables",
    "Strings",
    "Numbers",
    "Lists",
    "Indexing",
    "Slicing",
    "Loops",
    "For Loops",
    "Range",
    "Min and Max",
    "Sum",
    "Tuples",
    "Copying Lists",
    "Append",
    "Sort",
    "Reverse",
    "List Comprehension",
    "Functions",
    "Dictionaries",
    "Files"
]

print("\nLearning Topics:")

for topic in topics:
    print(topic)

print("First Five:", topics[:5])
print("Middle Topics:", topics[5:-5])
print("Last Five:", topics[-5:])

topics_copy = topics[:]

topics_copy.append("Modules")
topics_copy.append("Exceptions")

print("Updated Topics:", topics_copy ) 
print("\n--finish--")
    

    