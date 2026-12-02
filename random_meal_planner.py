import random

meals = {
    "Breakfast": ["Poha", "Idli", "Omelette", "Upma"],
    "Lunch": ["Rice and Dal", "Veg Thali", "Paneer Curry"],
    "Dinner": ["Roti and Sabzi", "Khichdi", "Fried Rice"]
}

print("Today's Random Meal Plan")

for meal, options in meals.items():
    selected = random.choice(options)
    print(meal + ":", selected)
