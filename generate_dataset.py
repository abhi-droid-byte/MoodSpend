import pandas as pd
import random
from datetime import datetime, timedelta

# Configuration
NUM_ROWS = 100
START_DATE = datetime.now() - timedelta(days=10)

moods = ["Happy 🙂", "Neutral 😐", "Stressed 😤", "Sad 😔", "Bored 😴"]
categories = ["Food", "Shopping", "Entertainment", "Travel", "Bills"]

data = []
current_time = START_DATE

for i in range(NUM_ROWS):
    mood = random.choice(moods)
    category = random.choice(categories)

    hour = random.randint(6, 23)
    day_of_week = current_time.weekday()

    # Base spending
    amount = random.randint(100, 600)

    # Emotion-driven overspending logic
    if mood == "Stressed 😤" and hour >= 20:
        amount *= random.randint(2, 4)
    elif mood == "Bored 😴":
        amount *= random.randint(1, 2)
    elif mood == "Happy 🙂" and category == "Entertainment":
        amount *= random.randint(1, 2)

    time_gap = random.randint(20, 300)

    data.append([
        i + 1,
        current_time.strftime("%Y-%m-%d %H:%M"),
        amount,
        category,
        mood,
        hour,
        day_of_week,
        time_gap
    ])

    current_time += timedelta(minutes=time_gap)

df = pd.DataFrame(
    data,
    columns=[
        "expense_id",
        "timestamp",
        "amount",
        "category",
        "mood",
        "hour",
        "day_of_week",
        "time_gap_minutes"
    ]
)

df.to_csv("expenses.csv", index=False)
print("✅ expenses.csv generated with 100 rows")