from flask import Flask, render_template, request, jsonify
from utils.gemini_api import get_gemini_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"response": "Please enter a question."})

    user_message = data["message"].strip()
    message = user_message.lower()

    # ==========================
    # Career Guidance Menu
    # ==========================

    if message in ["career guidance", "career"]:

        return jsonify({
            "response": """🎓 Career Options After MCA

1️⃣ Software Developer
2️⃣ Data Scientist
3️⃣ AI Engineer
4️⃣ Cybersecurity Analyst
5️⃣ Cloud Engineer
6️⃣ Full Stack Developer
7️⃣ UI/UX Designer
8️⃣ Database Administrator

👉 Type any career name to know more."""
        })

    # ==========================
    # Skills Menu
    # ==========================

    elif message in ["skills", "skill", "skills required"]:

        return jsonify({
            "response": """💻 Important Skills

• Python
• Java
• SQL
• HTML
• CSS
• JavaScript
• Communication Skills
• Problem Solving

👉 Type any skill name to learn more."""
        })

    # ==========================
    # Courses
    # ==========================

    elif message in ["courses", "course"]:

        return jsonify({
            "response": """📚 Recommended Courses

• Python
• Java Full Stack
• Data Science
• Artificial Intelligence
• Cloud Computing
• Cyber Security

👉 Type any course name to know more."""
        })

    # ==========================
    # Resume
    # ==========================

    elif message in ["resume", "resume tips"]:

        return jsonify({
            "response": """📝 Resume Tips

• Keep it one page
• Add Projects
• Mention Technical Skills
• Include Certifications
• Use Professional Format"""
        })

    # ==========================
    # Interview
    # ==========================

    elif message in ["interview", "interview questions"]:

        return jsonify({
            "response": """🎤 Interview Preparation

• HR Questions
• Technical Questions
• Coding Questions
• Aptitude Questions

👉 Type the topic name."""
        })

    # ==========================
    # Higher Studies
    # ==========================

    elif message in ["higher studies", "higher study"]:

        return jsonify({
            "response": """🎓 Higher Studies

• M.Tech
• MBA
• MS Abroad
• Ph.D

👉 Type any option to know more."""
        })

    # ==========================
    # Salary
    # ==========================

    elif message in ["salary", "salary information"]:

        return jsonify({
            "response": """💰 Average Salary After MCA

Software Developer : ₹4–10 LPA
Data Scientist : ₹6–15 LPA
AI Engineer : ₹8–18 LPA
Cyber Security : ₹6–12 LPA
Cloud Engineer : ₹7–15 LPA"""
        })

    # ==========================
    # OpenRouter AI
    # ==========================

    else:

        prompt = f"""
You are a Career Guidance Chatbot.

Answer only this question:

{user_message}

Rules:

1. Give only short answers.
2. Maximum 120 words.
3. Use headings.
4. Use bullet points.
5. Do not write long paragraphs.

Format:

📌 Description

🛠 Skills Required

🎓 Recommended Courses

💼 Top Companies

💰 Average Salary

🗺 Career Roadmap
"""

        bot_response = get_gemini_response(prompt)

        return jsonify({
            "response": bot_response
        })


if __name__ == "__main__":
    app.run(debug=True)