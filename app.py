from calorie_calculator import calculate_tdee, adjust_calories
from retriever import load_menu
from planner import generate_diet_plan


def main():

    print("\nAI Diet Planner\n")

    age = int(input("Age: "))
    height = float(input("Height (cm): "))
    weight = float(input("Weight (kg): "))
    gender = input("Gender (male/female): ")

    print("\nActivity Level:")
    print("sedentary / light / moderate / very active / extremely active")

    activity = input("Activity: ")

    tdee = calculate_tdee(age, weight, height, gender, activity)

    print("\nMaintenance Calories:", tdee)

    goal = input("\nGoal (gain/loss/maintain): ")

    target_calories = adjust_calories(tdee, goal)

    print("Target Calories:", target_calories)

    menu = load_menu()

    profile = {
        "age": age,
        "height": height,
        "weight": weight,
        "gender": gender,
        "activity": activity
    }

    diet_plan = generate_diet_plan(profile, menu, target_calories)

    print("\nRecommended Diet Plan:\n")
    print(diet_plan)


if __name__ == "__main__":
    main()