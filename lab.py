import streamlit as st
from openai import OpenAI
from datetime import datetime, timedelta
import json
import os
st.set_page_config(
    page_title="LearnMate AI",
    page_icon="🎓",
    layout="wide"
)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"]         
)
DB_FILE = "student_data.json"
if os.path.exists(DB_FILE):
    with open(DB_FILE, "r") as f:
        database = json.load(f)
else:
    database = {
        "topics": [],
        "quiz_scores": {},
        "doubts": {},
        "learning_style": "Basic",
        "study_sessions": [],
        "revision_dates": {},
        "streak": 0,
        "last_login": "",
        "strengths": [],
        "weaknesses": []
    }
def save_database():
    with open(DB_FILE, "w") as f:
        json.dump(database, f, indent=4)
if "answer" not in st.session_state:
    st.session_state.answer = ""
if "current_topic" not in st.session_state:
    st.session_state.current_topic = ""
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "quiz" not in st.session_state:
    st.session_state.quiz = ""
if "answers" not in st.session_state:
    st.session_state.answers = ""
if "subject" not in st.session_state:
    st.session_state.subject = ""
today = datetime.now().date()
if database["last_login"] == "":
    database["last_login"] = str(today)
    database["streak"] = 1
else:
    last = datetime.strptime(
        database["last_login"],
        "%Y-%m-%d"
    ).date()
    if today == last + timedelta(days=1):
        database["streak"] += 1
        database["last_login"] = str(today)
    elif today > last + timedelta(days=1):
        database["streak"] = 1
        database["last_login"] = str(today)
save_database()
with st.sidebar:
    st.title("📚 LearnMate AI")
    st.metric(
        "🔥 Consistency Score",
        database["streak"]
    )
    st.divider()
    menu = st.radio(
        "Choose Feature",
        [
            "📖 Learn",
            "❓ Doubt Mode",
            "📅 Study Planner",
            "📈 Progress Tracking",
            "🕒 Session History"
        ]
    )
if menu == "📖 Learn":
    st.title("🎓 LearnMate AI")
    subject = st.selectbox(
        "Select Subject",
        [
            "Mathematics",
            "Physics",
            "Chemistry",
            "Biology",
            "Computer Science",
            "Other"
        ]
    )
    topic = st.text_input("Enter Topic")
    style = st.selectbox(
        "Choose Learning Style",
        [
            "Basic",
            "Intermediate",
            "Advanced",
            "Exam Summary"
        ]
    )
    database["learning_style"] = style
    save_database()
    st.info(
        f"Preferred Learning Style: **{style}**"
    )
    if st.button("Start Learning"):
        if topic.strip() == "":
            st.warning("Please enter a topic first.")
        else:
            st.session_state.start_time = datetime.now()
            st.session_state.current_topic = topic
            st.session_state.subject = subject
            prompt = f"""
You are LearnMate AI.
Teach the topic: {topic}
Learning Style: {style}
Rules:
- Explain step by step.
- Use simple English.
- Give examples.
- Make learning interesting.
- End with a short summary.
"""
            try:
                with st.spinner("Generating explanation..."):
                    response = client.chat.completions.create(
                        model="openai/gpt-4o-mini",
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ]
                    )
                st.session_state.answer = (
                    response.choices[0].message.content
                )
                if topic not in database["topics"]:
                    database["topics"].append(topic)
                database["revision_dates"][topic] = str(
                    today + timedelta(days=7)
                )
                save_database()
            except Exception as e:
                st.error(f"AI Error: {e}")
    if st.session_state.answer:
        st.success("Explanation Generated")
        st.markdown(st.session_state.answer)
        if st.button("Finish Learning"):
            end_time = datetime.now()
            duration = (
                end_time -
                st.session_state.start_time
            ).seconds / 60
            database["study_sessions"].append(
                {
                    "topic": st.session_state.current_topic,
                    "minutes": duration
                }
            )
            if duration < 30:
                st.success("🚀 Fast Learner Detected!")
                database["learning_style"] = "Advanced"
            else:
                st.info("📘 Slow Learner Detected!")
                database["learning_style"] = "Basic"
            save_database()
            st.write(
                f"Time Spent: {duration:.1f} minutes"
            )
        if st.button("Generate Quiz"):
            quiz_prompt = f"""
Create exactly 5 MCQs on {topic}
Format:
Q1.
Question
A)
B)
C)
D)
Correct Answer: A
Do not give explanations.
"""
            try:
                with st.spinner("Generating Quiz..."):
                    response = client.chat.completions.create(
                        model="openai/gpt-4o-mini",
                        messages=[
                            {
                                "role": "user",
                                "content": quiz_prompt
                            }
                        ]
                    )
                quiz = response.choices[0].message.content
                questions = quiz.split("Correct Answer:")
                st.session_state.quiz = questions[0]
                st.session_state.answers = (
                    "Correct Answer:"
                    + "Correct Answer:".join(questions[1:])
                )
            except Exception as e:
                st.error(f"AI Error: {e}")
        if st.session_state.quiz:
            st.subheader("📝 Quiz")
            st.markdown(st.session_state.quiz)
            if st.button("Generate Answers"):
                st.subheader("✅ Answer Key")
                st.markdown(st.session_state.answers)
            score = st.number_input(
                "Enter Score (0-5)",
                min_value=0,
                max_value=5,
                step=1
            )
            if st.button("Evaluate"):
                database["quiz_scores"][topic] = score
                if score <= 2:
                    level = "Basic"
                elif score <= 4:
                    level = "Intermediate"
                else:
                    level = "Advanced"
                database["learning_style"] = level
                save_database()
                st.success(f"🎯 Your Level: {level}")
                revise_prompt = f"""
Student studied the topic "{topic}".
Quiz Score: {score}/5
Learning Level: {level}
Provide:
1. Topics to revise
2. Three practice questions
3. Short study tips
Keep the answer short and easy.
"""
                try:
                    revision = client.chat.completions.create(
                        model="openai/gpt-4o-mini",
                        messages=[
                            {
                                "role": "user",
                                "content": revise_prompt
                            }
                        ]
                    )
                    st.subheader("📚 Revision Plan")
                    st.markdown(
                        revision.choices[0].message.content
                    )
                except Exception as e:
                    st.error(f"AI Error: {e}")
elif menu == "❓ Doubt Mode":
    st.title("❓ Doubt Mode")
    subject = st.selectbox(
        "Select Subject",
        [
            "Mathematics",
            "Physics",
            "Chemistry",
            "Biology",
            "Computer Science",
            "Other"
        ]
    )
    doubt = st.text_area("Ask your doubt")
    if st.button("Solve Doubt"):
        if doubt.strip() == "":
            st.warning("Please enter your doubt.")
        else:
            if subject not in database["doubts"]:
                database["doubts"][subject] = 0
            database["doubts"][subject] += 1
            save_database()
            doubt_prompt = f"""
You are LearnMate AI.
Solve this student doubt:
Subject: {subject}
Question:
{doubt}
Explain step by step.
Use simple English.
Give examples wherever needed.
"""
            try:
                with st.spinner("Solving your doubt..."):
                    response = client.chat.completions.create(
                        model="openai/gpt-4o-mini",
                        messages=[
                            {
                                "role": "user",
                                "content": doubt_prompt
                            }
                        ]
                    )
                st.success("✅ Doubt Solved")
                st.markdown(
                    response.choices[0].message.content
                )
            except Exception as e:
                st.error(f"AI Error: {e}")
elif menu == "📅 Study Planner":
    st.title("📅 Study Planner")
    st.subheader("Upcoming Revision Schedule")
    if database["revision_dates"]:
        for topic, date in database["revision_dates"].items():
            st.info(f"📘 {topic} → {date}")
    else:
        st.warning("No revision schedule available.")
elif menu == "📈 Progress Tracking":
    st.title("📈 Progress Tracking")
    today_date = str(datetime.now().date())
    for topic, date in database["revision_dates"].items():
        if today_date >= date:
            st.warning(
                f"📚 Time to revise **{topic}** today!"
            )
    if database["doubts"]:
        max_subject = max(
            database["doubts"],
            key=database["doubts"].get
        )
        st.info(
            f"Subject needing more practice: **{max_subject}**"
        )
    total_time = sum(
        session["minutes"]
        for session in database["study_sessions"]
    )
    st.metric(
        "Total Study Time (Minutes)",
        round(total_time, 1)
    )
    progress = min(
        len(database["topics"]) * 10,
        100
    )
    st.progress(progress / 100)
    st.write(
        f"Overall Progress: **{progress}%**"
    )
    if len(database["study_sessions"]) >= 5:
        weak_topics = []
        strong_topics = []
        for topic in database["topics"]:
            score = database["quiz_scores"].get(topic, 0)
            if score >= 4:
                strong_topics.append(topic)
            else:
                weak_topics.append(topic)
        database["strengths"] = strong_topics
        database["weaknesses"] = weak_topics
        save_database()
        st.subheader("🤖 AI Learning Report")
        st.success("✅ Strengths")
        if strong_topics:
            for item in strong_topics:
                st.write(f"• {item}")
        else:
            st.write("No strong topics identified yet.")
        st.error("⚠️ Weak Topics")
        if weak_topics:
            for item in weak_topics:
                st.write(f"• {item}")
        else:
            st.write("No weak topics identified.")
        if weak_topics:
            weak_topic = weak_topics[0]
            st.subheader("🎯 Recommended Practice")
            st.info(
                f"We recommend practicing **{weak_topic}**."
            )
            if st.button("Generate Practice Quiz"):
                practice_prompt = f"""
Generate exactly 5 MCQs on {weak_topic}.
Format:
Q1.
Question
A)
B)
C)
D)
Correct Answer: A
Do not explain.
"""
                try:
                    with st.spinner("Generating Practice Quiz..."):
                        response = client.chat.completions.create(
                            model="openai/gpt-4o-mini",
                            messages=[
                                {
                                    "role": "user",
                                    "content": practice_prompt
                                }
                            ]
                        )
                    st.markdown(
                        response.choices[0].message.content
                    )
                except Exception as e:
                    st.error(f"AI Error: {e}")
elif menu == "🕒 Session History":
    st.title("🕒 Session History")
    if database["study_sessions"]:
        for session in database["study_sessions"]:
            st.write(
                f"📘 {session['topic']} "
                f"({round(session['minutes'],2)} mins)"
            )
    else:
        st.info("No study sessions yet.")
    st.divider()
    st.subheader("📚 Topics Learned")
    if database["topics"]:
        for topic in database["topics"]:
            st.write(f"✅ {topic}")
    else:
        st.info("No topics learned yet.")
st.divider()
if database["quiz_scores"]:
    average = (
        sum(database["quiz_scores"].values())
        / len(database["quiz_scores"])
    )
    st.subheader("📊 Overall Performance")
    st.metric(
        "Average Quiz Score",
        f"{average:.2f}/5"
    )
    if average >= 4:
        st.success(
            "🌟 Excellent! LearnMate AI will provide more advanced content next time."
        )
    elif average >= 2:
        st.warning(
            "👍 Good progress! Continue revising your weak topics."
        )
    else:
        st.error(
            "📚 Focus more on weak topics. LearnMate AI will simplify concepts."
        )
save_database()