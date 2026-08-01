# 🎓 LearnMate AI
LearnMate AI is an AI-powered personalized learning assistant developed using **Python**, **Streamlit**, and the **OpenRouter API**. The application provides interactive learning by generating AI-based explanations, solving student doubts, creating quizzes, tracking progress, and preparing personalized revision plans.
---
# 📌 Features
- 📖 AI-powered topic explanation
- ❓ Doubt solving with step-by-step answers
- 📝 Automatic MCQ quiz generation
- ✅ Quiz evaluation and performance analysis
- 📅 Smart revision planner
- 📈 Progress tracking dashboard
- 🕒 Study session history
- 🔥 Daily consistency (streak) tracking
- 🤖 AI-generated revision plans
- 💪 Identification of strengths and weak topics
---
# 🛠 Technologies Used
- Python
- Streamlit
- OpenRouter API
- OpenAI Python SDK
- JSON Database
---
# 📂 Project Structure
LearnMate-AI/
│
├── lab.py                  # Main Streamlit application
├── student_data.json       # Stores student progress
├── requirements.txt        # Required Python libraries
├── README.md               # Project documentation
├── .gitignore              # Git ignore file
│
├── plugins/
│   ├── __init__.py
│   ├── learn.py
│   ├── doubt.py
│   ├── planner.py
│   ├── progress.py
│   ├── history.py
│   ├── quiz.py
│   ├── revision.py
│   ├── analytics.py
│   └── ai_utils.py
│
└── assets/
    └── logo.png
# ⚙️ Installation
Clone the repository:
```bash
git clone https://github.com/your-username/LearnMate-AI.git
```
Move into the project directory:
```bash
cd LearnMate-AI
```
Install the required packages:
```bash
pip install -r requirements.txt
```
---
# ▶️ Running the Application
Run the Streamlit application using:
```bash
streamlit run app.py
```
The application will open automatically in your default web browser.
# 🚀 Workflow
1. Launch the application.
2. Select a feature from the sidebar.
3. Choose a subject and enter a topic.
4. Select the preferred learning style.
5. Generate AI-based explanations.
6. Take quizzes to assess understanding.
7. View quiz scores and personalized revision plans.
8. Track learning progress and study sessions.
9. Review weak topics and improve performance.
# 📊 Modules
### 📖 Learn Module
- AI-generated explanations
- Multiple learning styles
- Topic summary
### ❓ Doubt Mode
- AI-based doubt solving
- Subject-wise tracking
### 📝 Quiz Module
- Automatic MCQ generation
- Answer key generation
- Quiz evaluation
### 📅 Study Planner
- Revision scheduling
- Topic reminders
### 📈 Progress Tracking
- Study time calculation
- Progress percentage
- Strength and weakness analysis
### 🕒 Session History
- Previously learned topics
- Study session records
# 📁 Database
The application stores student information in a local JSON file.
Stored information includes:
- Topics learned
- Quiz scores
- Doubts asked
- Learning style
- Study sessions
- Revision dates
- Daily streak
- Strengths
- Weaknesses
# 🌟 Future Enhancements
- Voice-based learning
- PDF notes generation
- Flashcards
- Mind map generation
- Multiple language support
- Dark mode
- Cloud database integration
- Student login system
- Teacher dashboard
- Leaderboard and achievements
# 👨‍💻 Author
**Ramya**
Developed as an AI-powered educational assistant using Streamlit and OpenRouter API.
# 📄 License
This project is intended for educational and learning purposes.
