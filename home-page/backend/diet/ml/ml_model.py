import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Sample data for illustrative purposes
# Each row is a user profile: [age, weight, height, activity_level (1-5), goal (1=weight_loss, 2=maintain, 3=muscle_gain)]
# Output is the daily calories needed.
data = np.array([
    [25, 70, 175, 3, 1],  # weight loss
    [30, 80, 180, 2, 2],  # maintain
    [22, 65, 160, 4, 3],  # muscle gain
    [35, 90, 170, 1, 1],  # weight loss
    [28, 75, 165, 5, 3],  # muscle gain
    [40, 85, 180, 3, 2],  # maintain
])

# Target calories based on these profiles (for simplicity)
calories = np.array([1800, 2500, 3000, 1700, 3200, 2600])

# Fit a model (RandomForestRegressor) to predict daily calories based on profile
model = RandomForestRegressor()
model.fit(data, calories)

# Diet plan templates based on different combinations
DIET_PLANS = {
    # Weight Loss Plans
    "weight_loss_beginner_veg": {
        "breakfast": ["Oatmeal with berries", "Greek yogurt", "Green tea"],
        "lunch": ["Quinoa salad", "Mixed vegetables", "Lentil soup"],
        "dinner": ["Grilled tofu", "Steamed broccoli", "Brown rice"],
        "snacks": ["Almonds (10 pieces)", "Apple"],
        "calories": 1600,
        "protein": "60g",
        "carbs": "180g",
        "fat": "45g"
    },
    "weight_loss_beginner_nonveg": {
        "breakfast": ["Egg white omelette", "Whole grain toast", "Green tea"],
        "lunch": ["Grilled chicken breast", "Mixed salad", "Quinoa"],
        "dinner": ["Baked fish", "Steamed vegetables", "Sweet potato"],
        "snacks": ["Greek yogurt", "Berries"],
        "calories": 1700,
        "protein": "120g",
        "carbs": "150g",
        "fat": "50g"
    },
    "weight_loss_advanced_veg": {
        "breakfast": ["Protein smoothie", "Chia seeds", "Almond milk"],
        "lunch": ["Tempeh stir-fry", "Brown rice", "Mixed greens"],
        "dinner": ["Lentil curry", "Cauliflower rice", "Spinach"],
        "snacks": ["Protein bar", "Cucumber slices"],
        "calories": 1400,
        "protein": "80g",
        "carbs": "120g",
        "fat": "40g"
    },
    "weight_loss_advanced_nonveg": {
        "breakfast": ["Protein shake", "Oatmeal", "Banana"],
        "lunch": ["Turkey breast", "Quinoa", "Asparagus"],
        "dinner": ["Salmon", "Zucchini noodles", "Green beans"],
        "snacks": ["Cottage cheese", "Carrot sticks"],
        "calories": 1500,
        "protein": "140g",
        "carbs": "100g",
        "fat": "45g"
    },

    # Maintenance Plans
    "maintain_beginner_veg": {
        "breakfast": ["Avocado toast", "Smoothie bowl", "Nuts"],
        "lunch": ["Chickpea salad", "Whole grain bread", "Hummus"],
        "dinner": ["Mushroom risotto", "Mixed vegetables", "Olive oil"],
        "snacks": ["Dark chocolate", "Fruit"],
        "calories": 2200,
        "protein": "70g",
        "carbs": "250g",
        "fat": "80g"
    },
    "maintain_beginner_nonveg": {
        "breakfast": ["Scrambled eggs", "Whole grain toast", "Avocado"],
        "lunch": ["Chicken sandwich", "Mixed salad", "Olive oil dressing"],
        "dinner": ["Grilled salmon", "Quinoa", "Roasted vegetables"],
        "snacks": ["Greek yogurt", "Nuts"],
        "calories": 2400,
        "protein": "120g",
        "carbs": "220g",
        "fat": "90g"
    },
    "maintain_advanced_veg": {
        "breakfast": ["Protein pancakes", "Maple syrup", "Berries"],
        "lunch": ["Tofu bowl", "Brown rice", "Edamame"],
        "dinner": ["Lentil pasta", "Tomato sauce", "Nutritional yeast"],
        "snacks": ["Protein shake", "Dark chocolate"],
        "calories": 2600,
        "protein": "90g",
        "carbs": "280g",
        "fat": "100g"
    },
    "maintain_advanced_nonveg": {
        "breakfast": ["Protein oatmeal", "Peanut butter", "Banana"],
        "lunch": ["Tuna salad", "Whole grain wrap", "Mixed greens"],
        "dinner": ["Beef stir-fry", "Brown rice", "Broccoli"],
        "snacks": ["Protein bar", "Almonds"],
        "calories": 2800,
        "protein": "150g",
        "carbs": "250g",
        "fat": "110g"
    },

    # Muscle Gain Plans
    "muscle_gain_beginner_veg": {
        "breakfast": ["Protein smoothie", "Oatmeal", "Chia seeds"],
        "lunch": ["Quinoa bowl", "Tempeh", "Mixed vegetables"],
        "dinner": ["Lentil curry", "Brown rice", "Spinach"],
        "snacks": ["Protein shake", "Nuts", "Fruit"],
        "calories": 2800,
        "protein": "120g",
        "carbs": "320g",
        "fat": "90g"
    },
    "muscle_gain_beginner_nonveg": {
        "breakfast": ["Eggs and toast", "Protein shake", "Banana"],
        "lunch": ["Chicken breast", "Sweet potato", "Green beans"],
        "dinner": ["Salmon", "Quinoa", "Asparagus"],
        "snacks": ["Greek yogurt", "Protein bar", "Nuts"],
        "calories": 3000,
        "protein": "180g",
        "carbs": "300g",
        "fat": "100g"
    },
    "muscle_gain_advanced_veg": {
        "breakfast": ["Protein pancakes", "Peanut butter", "Maple syrup"],
        "lunch": ["Tofu stir-fry", "Brown rice", "Edamame"],
        "dinner": ["Lentil pasta", "Nutritional yeast", "Mixed vegetables"],
        "snacks": ["Protein shake", "Dark chocolate", "Nuts"],
        "calories": 3200,
        "protein": "140g",
        "carbs": "350g",
        "fat": "120g"
    },
    "muscle_gain_advanced_nonveg": {
        "breakfast": ["Protein oatmeal", "Eggs", "Berries"],
        "lunch": ["Turkey breast", "Sweet potato", "Broccoli"],
        "dinner": ["Beef steak", "Quinoa", "Green beans"],
        "snacks": ["Protein shake", "Greek yogurt", "Almonds"],
        "calories": 3500,
        "protein": "220g",
        "carbs": "320g",
        "fat": "130g"
    }
}

def get_activity_level_name(level):
    """Convert activity level number to name"""
    activity_levels = {
        "1": "beginner",
        "2": "beginner",  # Advanced beginner still beginner
        "3": "moderate",
        "4": "advanced",
        "5": "advanced"  # Expert level as advanced
    }
    return activity_levels.get(str(level), "beginner")

def get_goal_name(goal):
    """Convert goal number to name"""
    goals = {
        "1": "weight_loss",
        "2": "maintain",
        "3": "muscle_gain"
    }
    return goals.get(str(goal), "maintain")

def get_dietary_preference(preference):
    """Convert dietary preference to standardized format"""
    preference_lower = preference.lower().strip()
    if "veg" in preference_lower or "vegetarian" in preference_lower:
        return "veg"
    else:
        return "nonveg"

def generate_diet_plan(user_profile):
    """
    Generate a diet plan based on the user's profile.
    Incorporates activity level, goals, and dietary preferences.
    
    Parameters:
        user_profile (UserProfile): The user profile data.
    
    Returns:
        dict: Generated diet plan.
    """
    # Convert user profile into the correct format for prediction
    profile_data = np.array([[user_profile.age, 
                              user_profile.weight, 
                              user_profile.height, 
                              user_profile.activity_level,
                              user_profile.goal]])
    
    # Predict calories needed using the model
    predicted_calories = model.predict(profile_data)[0]
    
    # Get plan parameters
    activity_level = get_activity_level_name(user_profile.activity_level)
    goal = get_goal_name(user_profile.goal)
    dietary_pref = get_dietary_preference(user_profile.dietary_preferences)
    
    # Create plan key
    plan_key = f"{goal}_{activity_level}_{dietary_pref}"
    
    # Get the appropriate diet plan
    if plan_key in DIET_PLANS:
        plan = DIET_PLANS[plan_key].copy()
        # Update calories based on ML prediction
        plan["calories"] = int(predicted_calories)
        plan["activity_level"] = activity_level
        plan["goal"] = goal
        plan["dietary_preference"] = dietary_pref
        plan["recommendations"] = get_recommendations(goal, activity_level, dietary_pref)
    else:
        # Fallback plan
        plan = {
            "breakfast": ["Oatmeal", "Fruits", "Milk"],
            "lunch": ["Mixed salad", "Quinoa", "Vegetables"],
            "dinner": ["Grilled protein", "Brown rice", "Steamed vegetables"],
            "snacks": ["Nuts", "Yogurt"],
            "calories": int(predicted_calories),
            "activity_level": activity_level,
            "goal": goal,
            "dietary_preference": dietary_pref,
            "recommendations": get_recommendations(goal, activity_level, dietary_pref)
        }
    
    return plan

def get_recommendations(goal, activity_level, dietary_pref):
    """Get personalized recommendations based on user profile"""
    recommendations = {
        "general": [
            "Drink at least 8 glasses of water daily",
            "Eat slowly and mindfully",
            "Include a variety of colorful vegetables"
        ]
    }
    
    if goal == "weight_loss":
        recommendations["specific"] = [
            "Create a calorie deficit of 300-500 calories",
            "Focus on high-fiber foods to stay full longer",
            "Include protein with every meal",
            "Limit processed foods and added sugars"
        ]
    elif goal == "muscle_gain":
        recommendations["specific"] = [
            "Consume 1.6-2.2g protein per kg body weight",
            "Eat 5-6 smaller meals throughout the day",
            "Include complex carbohydrates for energy",
            "Time protein intake around workouts"
        ]
    else:  # maintain
        recommendations["specific"] = [
            "Maintain consistent meal timing",
            "Balance macronutrients (40% carbs, 30% protein, 30% fat)",
            "Include healthy fats in your diet",
            "Stay active with regular exercise"
        ]
    
    if activity_level in ["advanced", "moderate"]:
        recommendations["activity"] = [
            "Include pre-workout nutrition",
            "Post-workout protein within 30 minutes",
            "Consider sports nutrition supplements",
            "Stay hydrated during workouts"
        ]
    
    if dietary_pref == "veg":
        recommendations["dietary"] = [
            "Include plant-based protein sources",
            "Consider B12 supplementation",
            "Combine grains and legumes for complete protein",
            "Include iron-rich foods with vitamin C"
        ]
    
    return recommendations