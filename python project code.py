
class GymDietPlanner:

    def __init__(self):
        self.name = ""
        self.age = 0
        self.gender = ""
        self.height = 0
        self.weight = 0
        self.goal = ""
        self.food = ""
        self.activity = 0

    def get_details(self):
        print("----- ENTER YOUR DETAILS -----")
        self.name = input("enter your name: ")
        self.age = int(input("enter your age: "))
        self.gender = input("gender (male/female): ").lower()
        self.height = float(input("height in cm: "))
        self.weight = float(input("weight in kg: "))
        self.goal = input("goal (gain/loss/maintain): ").lower()
        self.food = input("food (veg/non-veg): ").lower()

        print("\nselect activity level")
        print("1. low activity")
        print("2. medium activity")
        print("3. high activity")
        self.activity = int(input("enter your choice: "))

    def calculate_calories(self):
        bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age

        if self.gender == "male":
            bmr += 5
        else:
            bmr -= 161

        activity = {
            1: 1.2,
            2: 1.55,
            3: 1.725
        }

        factor = activity.get(self.activity, 1.2)
        calories = bmr * factor

        if self.goal == "gain":
            calories += 300
        elif self.goal == "loss":
            calories -= 300

        return bmr, calories

    def display_details(self, bmr, calories):
        bmi = self.weight / ((self.height / 100) ** 2)

        print("\n----- YOUR DIET PLAN -----")
        print("name:", self.name)
        print("age:", self.age)
        print("gender:", self.gender)
        print("weight:", self.weight, "kg")
        print("height:", self.height, "cm")
        print("bmi:", round(bmi, 2))
        print("bmr:", round(bmr))
        print("daily calories:", round(calories))

        if self.goal == "gain":
            print("fitness goal: muscle gain")
        elif self.goal == "loss":
            print("fitness goal: weight loss")
        else:
            print("fitness goal: weight maintenance")

    def select_meals(self):
        meals = {
            "veg": {
                "breakfast": [
                    ("oats", 60, "g"),
                    ("milk", 250, "ml"),
                    ("banana", 1, "medium")
                ],
                "lunch": [
                    ("rice", 150, "g"),
                    ("dal", 150, "g"),
                    ("vegetables", 100, "g")
                ],
                "evening": [
                    ("sprouts", 100, "g"),
                    ("nuts", 15, "g")
                ],
                "dinner": [
                    ("chapati", 2, "pieces"),
                    ("paneer", 100, "g"),
                    ("salad", 100, "g")
                ]
            },
            "non-veg": {
                "breakfast": [
                    ("eggs", 2, "pieces"),
                    ("oats", 50, "g"),
                    ("banana", 1, "medium")
                ],
                "lunch": [
                    ("rice", 150, "g"),
                    ("chicken", 120, "g"),
                    ("vegetables", 100, "g")
                ],
                "evening": [
                    ("curd", 150, "g"),
                    ("nuts", 15, "g")
                ],
                "dinner": [
                    ("chapati", 2, "pieces"),
                    ("chicken", 100, "g"),
                    ("salad", 100, "g")
                ]
            }
        }

        return meals.get(self.food, meals["veg"])

    def display_meals(self, calories, bmr):
        meals = self.select_meals()

        portion = calories / (bmr * 1.2)

        print("\n----- YOUR DAILY MEAL QUANTITIES -----")

        for meal, items in meals.items():
            print("\n", meal.upper())

            for item, quantity, unit in items:
                adjusted = quantity * portion

                if unit in ["g", "ml"]:
                    adjusted = round(adjusted / 5) * 5
                    adjusted = int(adjusted)
                else:
                    adjusted = max(1, round(adjusted))

                print("-", item, ":", adjusted, unit)

    def calculate_water(self):
        water = self.weight * 35
        litres = water / 1000

        print("\n----- DAILY WATER INTAKE -----")
        print("body weight:", self.weight, "kg")
        print("daily water:", round(litres, 2), "litres")
        print("drink water regularly throughout the day.")

    def display_tips(self):
        print("\n----- HEALTH TIPS -----")
        print("1. Drink enough water.")
        print("2. Exercise regularly.")
        print("3. Get enough sleep.")
        print("4. Eat a balanced diet.")
        print("5. Follow your fitness routine.")
        print("6. Avoid skipping meals.")

    def start(self):
        try:
            self.get_details()
            bmr, calories = self.calculate_calories()
            self.display_details(bmr, calories)
            self.display_meals(calories, bmr)
            self.calculate_water()
            self.display_tips()

        except (ValueError, ZeroDivisionError):
            print("please enter valid numerical details.")


planner = GymDietPlanner()
planner.start()
