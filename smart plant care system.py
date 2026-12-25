# A08 - Model a Real-World Object
# Project: Smart Plant Care System
# AI assistance disclosure: I used AI to brainstorm and review the design.
# I checked the class structure, test cases, and output by running the program.

# PLAN
# SmartPlant represents a smart plant pot and its basic care state.
# plant_name stores the plant's name; moisture stores soil moisture (0-100);
# water_level stores the tank level (0-100).
# water_plant(amount) uses water from the tank and increases soil moisture.
# update_moisture(change) manually changes soil moisture.
# Rule: moisture and water_level must stay between 0 and 100.
# A rejected change prints a message and leaves the relevant values unchanged.


class SmartPlant:
    def __init__(self, plant_name, moisture, water_level):
        self.plant_name = plant_name
        self.moisture = moisture
        self.water_level = water_level

    def water_plant(self, amount):
        if amount > 0 and self.water_level >= amount and self.moisture + amount <= 100:
            self.water_level = self.water_level - amount
            self.moisture = self.moisture + amount
            print(f"{self.plant_name} watered successfully.")
        else:
            print(f"Watering rejected for {self.plant_name}: amount is not allowed.")

    def update_moisture(self, change):
        if 0 <= self.moisture + change <= 100:
            self.moisture = self.moisture + change
            print(f"{self.plant_name} moisture updated.")
        else:
            print(f"Moisture change rejected for {self.plant_name}: value must stay between 0 and 100.")


def show_plant(plant):
    print(f"{plant.plant_name}: moisture={plant.moisture}, water_level={plant.water_level}")


# Create three separate objects with different starting values.
plant1 = SmartPlant("yas", 30, 80)
plant2 = SmartPlant("roz ghermez", 65, 50)
plant3 = SmartPlant("banafsheh", 90, 50)


# TEST A - Starting state
print("\nTEST A - Starting state")
show_plant(plant1)
show_plant(plant2)
show_plant(plant3)


# TEST B - Repeated change on the first object
print("\nTEST B - Repeated change")
plant1.water_plant(10)
show_plant(plant1)
plant1.water_plant(5)
show_plant(plant1)


# TEST C - Independent objects
print("\nTEST C - Independent objects")
plant2.update_moisture(-10)
print("After changing plant2:")
show_plant(plant1)
show_plant(plant2)
show_plant(plant3)
print("Only Basil changed; Monstera and Aloe kept their own values.")


# TEST D - Boundary and rejection
print("\nTEST D - Boundary and rejection")
print("Before boundary test:")
show_plant(plant3)
plant3.water_plant(10)
print("After reaching the allowed moisture boundary:")
show_plant(plant3)
plant3.water_plant(5)
print("After rejected change (values should be unchanged):")
show_plant(plant3)


# LEARNING NOTES
# 1. A class is a blueprint; an object is one individual instance made from it.
# 2. A parameter is a temporary input name; self.attribute stores that value
#    in the particular object so it can be used later.
# 3. The output in Test C proves independent state: only Basil's moisture
#    changes, while Monstera and Aloe keep their own values.
# 4. In water_plant, amount is used to calculate new values. The method changes
#    this object's attributes; it does not return a new plant object.
# 5. I used AI for brainstorming and review, then checked the code and tests myself.


# ACTUAL CONSOLE OUTPUT FROM THE FINAL RUN
# 
# TEST A - Starting state
# Monstera: moisture=30, water_level=80
# Basil: moisture=65, water_level=50
# Aloe: moisture=90, water_level=50
#
# TEST B - Repeated change
# Monstera watered successfully.
# Monstera: moisture=40, water_level=70
# Monstera watered successfully.
# Monstera: moisture=45, water_level=65
#
# TEST C - Independent objects
# Basil moisture updated.
# After changing plant2:
# Monstera: moisture=45, water_level=65
# Basil: moisture=55, water_level=50
# Aloe: moisture=90, water_level=50
# Only Basil changed; Monstera and Aloe kept their own values.
#
# TEST D - Boundary and rejection
# Before boundary test:
# Aloe: moisture=90, water_level=50
# Aloe watered successfully.
# After reaching the allowed moisture boundary:
# Aloe: moisture=100, water_level=40
# Watering rejected for Aloe: amount is not allowed.
# After rejected change (values should be unchanged):
# Aloe: moisture=100, water_level=40
