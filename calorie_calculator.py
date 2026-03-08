def calculate_tdee(age, weight, height, gender, activity):

    if gender.lower() == "male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    activity_multiplier = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "very active": 1.725,
        "extremely active": 1.9
    }

    tdee = bmr * activity_multiplier[activity]

    return round(tdee)


def adjust_calories(tdee, goal):

    if goal == "loss":
        return tdee - 500
    elif goal == "gain":
        return tdee + 400
    else:
        return tdee