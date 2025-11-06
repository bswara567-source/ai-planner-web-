import pandas as pd
from datetime import datetime
import os

HISTORY_DIR = "history"
os.makedirs(HISTORY_DIR, exist_ok=True)

def save_plan(plan_df, name="daily_routine"):
    date = datetime.now().strftime("%Y-%m-%d")
    filename = f"{HISTORY_DIR}/{name}_{date}.csv"
    plan_df.to_csv(filename, index=False)

def log_feedback(plan_df):
    print("\n✅ Mark completed tasks (yes/no):")
    feedback = []
    for _, row in plan_df.iterrows():
        status = input(f"{row['Time']} - {row['Task']}: ").strip().lower()
        feedback.append("yes" if status.startswith("y") else "no")
    plan_df["Completed"] = feedback
    save_plan(plan_df, name="feedback")
    return plan_df
