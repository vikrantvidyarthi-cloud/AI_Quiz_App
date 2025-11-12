import streamlit as st

st.set_page_config(page_title="AI Quiz App", page_icon="🤖")

st.title("🤖 Artificial Intelligence Quiz")
st.write("Welcome to your Class 10 AI Project Quiz! 🎓")
st.write("There are 30 questions — starting easy and getting harder. Each question has different points based on difficulty.")

# ----------------------------
# QUIZ DATA (30 Questions)
# ----------------------------
questions = [
    # --- EASY (1 point each) ---
    {"question": "1. What does AI stand for?",
     "options": ["Artificial Integration", "Artificial Intelligence", "Automated Internet", "Advanced Interface"],
     "answer": "Artificial Intelligence", "points": 1,
     "explanation": "AI stands for Artificial Intelligence — machines that mimic human intelligence."},

    {"question": "2. Which of these is an example of AI in daily life?",
     "options": ["Electric bulb", "Calculator", "Virtual Assistant (like Alexa)", "Fan"],
     "answer": "Virtual Assistant (like Alexa)", "points": 1,
     "explanation": "Virtual assistants like Alexa and Siri use AI to understand voice commands."},

    {"question": "3. Which programming language is most used in AI?",
     "options": ["Python", "HTML", "CSS", "C"],
     "answer": "Python", "points": 1,
     "explanation": "Python is most used in AI due to libraries like TensorFlow and scikit-learn."},

    {"question": "4. Which company created ChatGPT?",
     "options": ["Google", "Microsoft", "OpenAI", "IBM"],
     "answer": "OpenAI", "points": 1,
     "explanation": "ChatGPT was created by OpenAI, an AI research organization."},

    {"question": "5. AI is used in which of the following fields?",
     "options": ["Healthcare", "Education", "Banking", "All of the above"],
     "answer": "All of the above", "points": 1,
     "explanation": "AI is used in multiple sectors including healthcare, banking, and education."},

    {"question": "6. What is Machine Learning?",
     "options": ["Machines learning from data", "Machines made of metal", "Learning to build machines", "A computer game"],
     "answer": "Machines learning from data", "points": 1,
     "explanation": "Machine Learning means teaching machines to learn from data."},

    {"question": "7. What is the brain of a computer called?",
     "options": ["RAM", "Processor", "CPU", "Monitor"],
     "answer": "CPU", "points": 1,
     "explanation": "The CPU (Central Processing Unit) acts as the brain of the computer."},

    {"question": "8. What is the full form of NLP in AI?",
     "options": ["Natural Language Processing", "New Learning Program", "Neural Logic Programming", "Network Level Process"],
     "answer": "Natural Language Processing", "points": 1,
     "explanation": "NLP stands for Natural Language Processing — AI that helps computers understand human language."},

    {"question": "9. Which of these is NOT an AI application?",
     "options": ["Speech Recognition", "Weather Forecasting", "Face Detection", "Keyboard Typing"],
     "answer": "Keyboard Typing", "points": 1,
     "explanation": "Keyboard typing is not AI-based; it's a basic input method."},

    {"question": "10. AI robots can think exactly like humans. True or False?",
     "options": ["True", "False"],
     "answer": "False", "points": 1,
     "explanation": "AI can mimic human logic but not emotions or consciousness."},

    # --- MODERATE (2 & 3 points) ---
    {"question": "11. Which of these is a type of AI?",
     "options": ["Narrow AI", "Wide AI", "Big AI", "Simple AI"],
     "answer": "Narrow AI", "points": 2,
     "explanation": "Narrow AI performs specific tasks, like chatbots or face recognition."},

    {"question": "12. Which of these is an AI language model?",
     "options": ["ChatGPT", "MS Paint", "WordPad", "Excel"],
     "answer": "ChatGPT", "points": 2,
     "explanation": "ChatGPT is a large language model that understands and generates text."},

    {"question": "13. What is Deep Learning?",
     "options": ["A type of Machine Learning", "A database", "A coding language", "A storage system"],
     "answer": "A type of Machine Learning", "points": 3,
     "explanation": "Deep Learning uses neural networks for pattern recognition and predictions."},

    {"question": "14. Which AI technology helps in self-driving cars?",
     "options": ["Computer Vision", "Word Processing", "File Management", "Web Browsing"],
     "answer": "Computer Vision", "points": 3,
     "explanation": "Computer Vision allows cars to detect objects and drive safely."},

    {"question": "15. AI can help doctors detect diseases. True or False?",
     "options": ["True", "False"],
     "answer": "True", "points": 3,
     "explanation": "AI helps doctors by analyzing medical data and scans efficiently."},

    # --- HARD (5 points each) ---
    {"question": "16. What are Artificial Neural Networks inspired by?",
     "options": ["Human Brain", "Electric Circuits", "DNA", "Computers"],
     "answer": "Human Brain", "points": 5,
     "explanation": "Neural networks are modeled after neurons in the human brain."},

    {"question": "17. What is the Turing Test used for?",
     "options": ["Checking AI intelligence", "Testing computer speed", "Programming robots", "Measuring accuracy"],
     "answer": "Checking AI intelligence", "points": 5,
     "explanation": "The Turing Test checks whether a machine can mimic human intelligence."},

    {"question": "18. Which AI algorithm helps recognize images?",
     "options": ["Convolutional Neural Networks", "Decision Trees", "Linear Regression", "K-Means"],
     "answer": "Convolutional Neural Networks", "points": 5,
     "explanation": "CNNs are deep learning algorithms for image recognition tasks."},

    {"question": "19. What is data in AI?",
     "options": ["Information used for training models", "A type of virus", "Code", "Game software"],
     "answer": "Information used for training models", "points": 5,
     "explanation": "Data gives AI systems examples to learn and make predictions."},

    {"question": "20. Which of the following is an ethical issue in AI?",
     "options": ["Bias in AI decisions", "Fast processing", "Automation", "File saving"],
     "answer": "Bias in AI decisions", "points": 5,
     "explanation": "Ethical AI ensures fairness and avoids discrimination."},

    # --- ADDITIONAL 10 (Hard Level) ---
    {"question": "21. Which of the following is an example of supervised learning?",
     "options": ["Predicting house prices", "Grouping customers by habits", "Finding similar images", "Detecting patterns without labels"],
     "answer": "Predicting house prices", "points": 5,
     "explanation": "Supervised learning uses labeled data to train models for prediction."},

    {"question": "22. What is data bias in AI?",
     "options": ["Using wrong code", "Unfair results due to incorrect data", "Hardware issue", "Slow algorithm"],
     "answer": "Unfair results due to incorrect data", "points": 5,
     "explanation": "Data bias leads to unfair or inaccurate results in AI decisions."},

    {"question": "23. Which of these is an AI-powered recommendation system?",
     "options": ["Netflix suggestions", "Notepad", "MS Word", "File Explorer"],
     "answer": "Netflix suggestions", "points": 5,
     "explanation": "Netflix uses AI to suggest content based on viewing history."},

    {"question": "24. What is the main goal of AI ethics?",
     "options": ["Make AI faster", "Reduce cost", "Ensure fairness and safety", "Increase robot speed"],
     "answer": "Ensure fairness and safety", "points": 5,
     "explanation": "AI ethics focuses on fairness, privacy, and accountability."},

    {"question": "25. What is Big Data?",
     "options": ["A large collection of data", "Small Excel files", "Only images", "A computer virus"],
     "answer": "A large collection of data", "points": 5,
     "explanation": "Big Data refers to huge datasets AI uses for analysis."},

    {"question": "26. Which of these tools is used for AI development?",
     "options": ["TensorFlow", "MS Paint", "Notepad", "Excel"],
     "answer": "TensorFlow", "points": 5,
     "explanation": "TensorFlow is a popular AI and ML library by Google."},

    {"question": "27. What is an AI chatbot?",
     "options": ["A program that talks to users", "A video game", "A robot dancer", "A file organizer"],
     "answer": "A program that talks to users", "points": 5,
     "explanation": "AI chatbots use NLP to communicate with users in human language."},

    {"question": "28. Which of these is an AI-based image recognition app?",
     "options": ["Google Lens", "MS Paint", "Notepad", "Calculator"],
     "answer": "Google Lens", "points": 5,
     "explanation": "Google Lens uses AI to identify text and objects from camera images."},

    {"question": "29. What does 'training an AI model' mean?",
     "options": ["Giving it data to learn from", "Downloading files", "Writing code once", "Turning on a computer"],
     "answer": "Giving it data to learn from", "points": 5,
     "explanation": "Training involves feeding large datasets so AI learns patterns."},

    {"question": "30. Why is AI important for future jobs?",
     "options": ["It replaces all humans", "It supports humans in smarter decision-making", "It deletes old systems", "It only works in robots"],
     "answer": "It supports humans in smarter decision-making", "points": 5,
     "explanation": "AI helps humans make data-based decisions and improves productivity."}
]

# ----------------------------
# QUIZ SECTION
# ----------------------------
st.subheader("📘 Quiz Section")

for i, q in enumerate(questions):
    st.write(f"**Q{i+1}. {q['question']}**")
    st.radio("Choose your answer:", q["options"], key=f"answer_{i}")

# ----------------------------
# SUBMIT SECTION (Fixed)
# ----------------------------
if "submitted" not in st.session_state:
    st.session_state.submitted = False

if st.button("Submit Quiz") and not st.session_state.submitted:
    st.session_state.submitted = True

if st.session_state.submitted:
    st.success("✅ Quiz submitted successfully!")
    total_score = 0

    for i, q in enumerate(questions):
        user_answer = st.session_state.get(f"answer_{i}")
        correct = q["answer"]
        st.write(f"**Q{i+1}. {q['question']}**")
        st.write(f"Your answer: {user_answer}")
        st.write(f"Correct answer: {correct}")
        st.info(f"Explanation: {q['explanation']}")
        if user_answer == correct:
            total_score += q["points"]

    st.write(f"### 🧾 Your Total Score: {total_score}")

    # GRADING SYSTEM
    if total_score >= 120:
        grade = "🌟 Excellent"
        advice = "Keep practicing advanced AI topics!"
    elif total_score >= 90:
        grade = "👍 Very Good"
        advice = "You’re doing great! Review higher-level AI topics."
    elif total_score >= 60:
        grade = "🙂 Good"
        advice = "Keep revising moderate-level AI concepts."
    elif total_score >= 30:
        grade = "😐 Needs Improvement"
        advice = "Revise the basic AI concepts more carefully."
    else:
        grade = "⚠️ Poor"
        advice = "Start again from easy-level questions and review examples."

    st.write(f"**Grade:** {grade}")
    st.write(f"**Advice:** {advice}")
