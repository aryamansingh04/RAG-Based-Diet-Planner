import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_diet_plan(profile, menu, target_calories):

    prompt = f"""
You are a nutrition planner.

User Profile:
Age: {profile['age']}
Gender: {profile['gender']}
Height: {profile['height']} cm
Weight: {profile['weight']} kg
Activity Level: {profile['activity']}

Target Calories: {target_calories}

Available Mess Menu:
Breakfast: {menu['breakfast']}
Lunch: {menu['lunch']}
Dinner: {menu['dinner']}
Snacks: {menu['snacks']}

IMPORTANT RULES:
- Use ONLY foods from the provided menu
- Do NOT show calculations
- Do NOT show reasoning
- Do NOT show adjustments
- Only output the FINAL DIET PLAN
- Keep calories approximately close to target

Output format STRICTLY like this:

Total Calorie to be consumed: number
RULES: 
Breakfast : 25% calories
Lunch: 35% calories
Dinner: 30% calories
Snacks: 10% calories

Breakfast
- item * quantity (calories)

Lunch
- item * quantity (calories)    

Dinner
- item * quantity (calories)

Snacks
- item * quantity (calories)
ALSO PRINT THE TOTAL CALORIES FOR EACH MEAL IN THE END OF THAT MEAL SECTION
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content