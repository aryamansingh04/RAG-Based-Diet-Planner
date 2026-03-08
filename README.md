# 🥗 AI Diet Planner (RAG-Based)

An **AI-powered personalized diet planner** that calculates a user's **maintenance calories (TDEE)** using body metrics and generates a **daily diet plan using a predefined mess/hostel menu**.

The system uses **LLM reasoning via the Groq API** to recommend meals that match the user's calorie target while restricting recommendations to **available mess food items**.

This makes the system practical for **college hostels, mess facilities, and controlled food environments** where food options are limited.

---

# 🚀 Features

- 🔢 Calculates **BMR and TDEE** using the **Mifflin-St Jeor Equation**
- 🧑‍⚕️ Accepts user parameters:
  - Age
  - Height
  - Weight
  - Gender
  - Activity Level
- 🎯 Supports fitness goals:
  - Weight Gain
  - Weight Loss
  - Maintenance
- 🍽️ Uses a **predefined mess food database**
- 🤖 Uses **Groq LLM** to generate optimized daily meal plans
- 📊 Intelligent calorie distribution across meals
- 🧾 Clean and structured diet output

---

# 🧠 How It Works

The system follows this AI pipeline:
