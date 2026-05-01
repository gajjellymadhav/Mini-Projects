import random

# -------------------------------
# Exercise Database
# -------------------------------
EXERCISES = {
    "cardio": ["Running", "Cycling", "Jump Rope", "Burpees"],
    "upper": ["Push-ups", "Pull-ups", "Bench Press", "Shoulder Press"],
    "lower": ["Squats", "Lunges", "Deadlifts", "Leg Press"],
    "core": ["Plank", "Sit-ups", "Russian Twists", "Leg Raises"]
}

# -------------------------------
# Helper Functions
# -------------------------------

def get_reps_sets(experience):
    if experience == "Beginner":
        return "3x10"
    elif experience == "Intermediate":
        return "4x12"
    else:
        return "5x15"


def get_cardio_time(duration):
    if duration == "30 mins":
        return "10 mins"
    elif duration == "45 mins":
        return "15 mins"
    else:
        return "20 mins"


def estimate_calories(goal, duration):
    base = {"30 mins": 150, "45 mins": 250, "60 mins": 350}
    multiplier = 1.2 if goal == "Fat Loss" else 1.0
    return int(base[duration] * multiplier)


# -------------------------------
# Core Workout Generator
# -------------------------------

def generate_workout_plan(user_data):
    goal = user_data["goal"]
    experience = user_data["experience"]
    days = user_data["days"]
    duration = user_data["duration"]
    workout_type = user_data["workout_type"]
    target_area = user_data["target_area"]

    plan = {}

    reps_sets = get_reps_sets(experience)
    cardio_time = get_cardio_time(duration)

    for day in range(1, days + 1):
        daily_plan = []

        # Fat Loss Logic
        if goal == "Fat Loss":
            daily_plan.append(f"{random.choice(EXERCISES['cardio'])} - {cardio_time}")
            daily_plan.append(f"{random.choice(EXERCISES['upper'])} - {reps_sets}")
            daily_plan.append(f"{random.choice(EXERCISES['core'])} - {reps_sets}")

        # Muscle Gain Logic
        elif goal == "Muscle Gain":
            daily_plan.append(f"{random.choice(EXERCISES['upper'])} - {reps_sets}")
            daily_plan.append(f"{random.choice(EXERCISES['lower'])} - {reps_sets}")
            daily_plan.append(f"{random.choice(EXERCISES['core'])} - {reps_sets}")

        # General Fitness
        else:
            daily_plan.append(f"{random.choice(EXERCISES['cardio'])} - {cardio_time}")
            daily_plan.append(f"{random.choice(EXERCISES['upper'])} - {reps_sets}")

        # Target Area Adjustment
        if target_area == "Upper Body":
            daily_plan.append(f"{random.choice(EXERCISES['upper'])} - {reps_sets}")
        elif target_area == "Lower Body":
            daily_plan.append(f"{random.choice(EXERCISES['lower'])} - {reps_sets}")

        plan[f"Day {day}"] = daily_plan

    # Extra Insights
    insights = {
        "estimated_calories": estimate_calories(goal, duration),
        "tip": "Stay hydrated and maintain proper form!"
    }

    return {
        "plan": plan,
        "insights": insights
    }