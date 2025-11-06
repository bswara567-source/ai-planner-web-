import pandas as pd
import os

def load_feedback():
    files = sorted([f for f in os.listdir("history") if f.startswith("feedback_")])
    if not files:
        return None
    df = pd.read_csv(f"history/{files[-1]}")
    return df

def adjust_goals(goals):
    df = load_feedback()
    if df is None:
        return goals

    missed = df[df["Completed"] == "no"]["Task"].tolist()
    print("\n📊 Missed tasks from last plan:")
    for task in missed:
        print(f" - {task}")

    adjusted = []
    for g in goals:
        if any(g.lower() in t.lower() for t in missed):
            adjusted.append(g)
            adjusted.append(g)  # boost weight
        else:
            adjusted.append(g)
    return adjusted
