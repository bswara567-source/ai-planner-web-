import streamlit as st
import pandas as pd
from datetime import datetime
import random
from memory import save_plan, log_feedback
from adaptive import adjust_goals

# --- Task logic ---
def generate_tasks(goal):
    if goal == "Gym":
        return ["Warm-up", "Strength training", "Cardio", "Stretching", "Protein intake"]
    elif goal == "Coding":
        return ["Design modules", "Write code", "Debug", "Refactor", "Document"]
    elif goal == "Study":
        return ["Read textbook", "Practice problems", "Revise notes", "Mock test"]
    elif goal == "Self-care":
        return ["Meditation", "Journaling", "Walk", "Digital detox"]
    else:
        return ["Focus work", "Reading", "Planning"]

def assign_tasks_to_times(times, goals):
    plan = []
    used_tasks = set()
    for time in times:
        goal = random.choice(goals)
        options = [t for t in generate_tasks(goal) if t not in used_tasks]
        task = random.choice(options) if options else "Free time"
        used_tasks.add(task)
        plan.append({"Time": time, "Task": task})
    return pd.DataFrame(plan)

def auto_weekly_plan(goals):
    week = []
    for i in range(7):
        day = (datetime.now() + pd.Timedelta(days=i)).strftime("%A")
        goal = random.choice(goals)
        tasks = random.sample(generate_tasks(goal), 2)
        week.append({"Day": day, "Focus": goal, "Tasks": tasks})
    return pd.DataFrame(week)

# --- Web UI ---
st.set_page_config(page_title="AI Planner", layout="centered")
st.title("🧠 Self-Developing AI Planner")

name = st.text_input("Your name", "Chetan")
wake = st.time_input("Wake-up time", value=datetime.strptime("06:30", "%H:%M"))
sleep = st.time_input("Sleep time", value=datetime.strptime("22:00", "%H:%M"))

goals = st.text_input("Enter your goals (comma-separated)", "Coding, Gym")
goals = [g.strip() for g in goals.split(",")]

habits = st.text_input("Enter habits to track (comma-separated)", "Meditate, Code")
habits = [h.strip() for h in habits.split(",")]

adjusted_goals = adjust_goals(goals)

st.subheader("🕒 Choose Your Time Slots")
times = st.multiselect("Select time slots (HH:MM)", 
    [f"{h:02d}:{m:02d}" for h in range(wake.hour, sleep.hour+1) for m in [0,30]])

if st.button("Generate Routine"):
    routine = assign_tasks_to_times(times, adjusted_goals)

    st.subheader("📋 Your Routine")
    edited = st.data_editor(routine, num_rows="dynamic")
    st.dataframe(edited)
    save_plan(edited)
    edited.to_csv("daily_routine.csv", index=False)
    st.success("Routine saved to daily_routine.csv")

    st.subheader("📈 Habit Tracker")
    habit_data = {}
    for h in habits:
        habit_data[h] = st.radio(f"Did you {h} today?", ["yes", "no"], horizontal=True)
    habit_df = pd.DataFrame([{**{"Date": datetime.now().strftime("%Y-%m-%d")}, **habit_data}])
    st.dataframe(habit_df)
    habit_df.to_csv("habit_tracker.csv", index=False)
    st.success("Habits saved to habit_tracker.csv")

    st.subheader("🗓️ Weekly Planner")
    week_df = auto_weekly_plan(goals)
    st.dataframe(week_df)
    week_df.to_csv("weekly_planner.csv", index=False)
    st.success("Weekly plan saved to weekly_planner.csv")

    st.subheader("📊 Completion Chart")
    if "Completed" in edited.columns:
        completed = edited["Completed"].value_counts()
        st.bar_chart(completed)

    log_feedback(edited)
