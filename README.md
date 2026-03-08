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

User Input  
(age, height, weight, gender, activity)

↓  

BMR Calculation  
(Mifflin-St Jeor Equation)

↓  

TDEE Calculation  
(Maintenance Calories)

↓  

Goal Adjustment  
(gain / loss / maintain)

↓  

Target Calories

↓  

Mess Menu Retrieval

↓  

LLM Diet Planning (Groq)

↓  

Final Diet Plan

---

# ⚙️ Maintenance Calories Calculation

The system calculates **Basal Metabolic Rate (BMR)** using the **Mifflin-St Jeor equation**.

### For Men

```
BMR = (10 × weight) + (6.25 × height) − (5 × age) + 5
```

### For Women

```
BMR = (10 × weight) + (6.25 × height) − (5 × age) − 161
```

Then multiply BMR by an **activity factor** to compute **TDEE (Total Daily Energy Expenditure)**.

| Activity Level | Multiplier |
|---|---|
Sedentary | 1.2 |
Lightly Active | 1.375 |
Moderately Active | 1.55 |
Very Active | 1.725 |
Extremely Active | 1.9 |

---

# 🎯 Goal Adjustment

| Goal | Adjustment |
|---|---|
Weight Loss | −500 kcal |
Weight Gain | +400 kcal |
Maintain | No change |

---

# 🍽 Meal Distribution

Calories are distributed across meals:

| Meal | Percentage |
|---|---|
Breakfast | 25% |
Lunch | 35% |
Dinner | 30% |
Snacks | 10% |

The AI generates meals **only from the available mess menu**.

---

# 📁 Project Structure

```
diet-rag/
│
├── app.py                # Main application
├── calorie_calculator.py # BMR and TDEE calculations
├── retriever.py          # Loads mess menu
├── planner.py            # Groq LLM diet generation
├── mess_menu.json        # Food database
├── requirements.txt
└── .env
```

---

# 🛠 Installation

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/ai-diet-planner.git
cd ai-diet-planner
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# 🔑 Setup Environment Variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:

https://console.groq.com

---

# ▶️ Running the Application

Run the program:

```
python app.py
```

Example input:

```
Age: 19
Height: 181
Weight: 70
Gender: male
Activity: moderate
Goal: gain
```

---

# 📊 Example Output

```
--- YOUR DAILY DIET PLAN ---

Breakfast
- 2 Idli – 240 kcal
- 1 Omelette – 150 kcal
- Milk – 120 kcal

Lunch
- Rice – 200 kcal
- Dal – 180 kcal
- Chicken Curry – 300 kcal
- Chapati – 120 kcal

Dinner
- 2 Chapati – 240 kcal
- Egg Curry – 220 kcal
- Vegetable Curry – 150 kcal

Snacks
- Banana – 90 kcal
- Roasted Peanuts – 150 kcal

Total Calories: ~3000 kcal
```

---

# 🧰 Technologies Used

- Python
- Groq API
- dotenv
- JSON-based food database
- Prompt-based AI planning

---

# 📈 Future Improvements

- 🍎 Macronutrient tracking (Protein / Carbs / Fat)
- 📅 Weekly diet planner
- 🌐 Streamlit web interface
- 📊 Nutrition database integration
- 🧠 Vector RAG with FAISS
- 📱 Mobile-friendly interface

---

# 💡 Use Cases

- Hostel nutrition planning
- Student fitness diet assistant
- Smart mess automation
- Personalized calorie-based meal planning

---

# 👨‍💻 Author

**Aryaman Singh**

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!