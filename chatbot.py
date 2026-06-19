"""
CODSOFT AI Internship - Task 1
Rule-Based College/Student Helper Chatbot
Author: Kareti Jahnavi Lakshmi
"""

import re
import random
from datetime import datetime

# ─────────────────────────────────────────────
#  RESPONSE BANK
# ─────────────────────────────────────────────

RESPONSES = {
    "greeting": [
        "Hey there! 👋 I'm StudyBot, your college assistant. How can I help you today?",
        "Hello! Ready to help you ace college life. What's on your mind?",
        "Hi! I'm here to make student life a little easier. Ask me anything!"
    ],
    "farewell": [
        "Good luck with your studies! Bye 👋",
        "Take care! Come back whenever you need help. 😊",
        "Goodbye! Keep grinding! 💪"
    ],
    "thanks": [
        "You're welcome! Anything else I can help with?",
        "Happy to help! 😊",
        "Anytime! That's what I'm here for."
    ],
    "study_tips": [
        "📚 Top study tips:\n"
        "  1. Use the Pomodoro technique – 25 min study, 5 min break\n"
        "  2. Teach concepts to someone else (or a rubber duck 🦆)\n"
        "  3. Practice active recall instead of passive re-reading\n"
        "  4. Review notes within 24 hours of a lecture\n"
        "  5. Get 7-8 hours of sleep – memory consolidates during sleep!"
    ],
    "exam_tips": [
        "📝 Exam preparation tips:\n"
        "  1. Start at least a week before – avoid last-minute cramming\n"
        "  2. Solve previous year question papers\n"
        "  3. Make a formula/concept cheat sheet for quick revision\n"
        "  4. Take mock tests under timed conditions\n"
        "  5. Stay hydrated and eat well on exam day!"
    ],
    "time_management": [
        "⏰ Time management for students:\n"
        "  1. Prioritize tasks using the Eisenhower Matrix (urgent vs important)\n"
        "  2. Plan your week every Sunday night\n"
        "  3. Use Google Calendar or Notion to track deadlines\n"
        "  4. Limit social media during study hours\n"
        "  5. Break big assignments into smaller daily tasks"
    ],
    "internship": [
        "💼 Internship advice:\n"
        "  1. Build projects on GitHub – quality over quantity\n"
        "  2. Tailor your resume for each application\n"
        "  3. Apply on LinkedIn, Internshala, and company career pages\n"
        "  4. Prepare for DSA rounds on LeetCode/HackerRank\n"
        "  5. Network with seniors who've interned at your target companies"
    ],
    "resume": [
        "📄 Resume tips for students:\n"
        "  1. Keep it to one page\n"
        "  2. Lead with a strong skills section (languages, frameworks, tools)\n"
        "  3. Quantify achievements – 'Improved accuracy by 15%' > 'Improved accuracy'\n"
        "  4. Include GitHub, LinkedIn, and portfolio links\n"
        "  5. Use action verbs: Built, Designed, Implemented, Optimized"
    ],
    "placement": [
        "🏆 Placement preparation:\n"
        "  1. DSA: Master arrays, strings, trees, graphs, DP on LeetCode\n"
        "  2. CS Fundamentals: DBMS, OS, CN, OOP\n"
        "  3. Projects: Have 2-3 solid projects you can explain in depth\n"
        "  4. HR rounds: Prepare your story – strengths, weaknesses, goals\n"
        "  5. Mock interviews: Practice with peers or use Pramp/Interviewing.io"
    ],
    "coding": [
        "💻 Learning to code better:\n"
        "  1. Pick one language and master it before jumping to others\n"
        "  2. Build real projects – even small ones teach a lot\n"
        "  3. Read other people's code on GitHub\n"
        "  4. Solve 1 DSA problem daily on LeetCode\n"
        "  5. Contribute to open source when comfortable"
    ],
    "mental_health": [
        "🧠 Student mental health matters:\n"
        "  1. It's okay to take breaks – burnout is real\n"
        "  2. Talk to a friend, mentor, or counselor when overwhelmed\n"
        "  3. Exercise regularly – even a 20-min walk helps\n"
        "  4. Don't compare your journey to others'\n"
        "  5. Celebrate small wins! Progress > Perfection"
    ],
    "cgpa": [
        "📊 About CGPA:\n"
        "  - Most top companies have a 6.5–7.0 CGPA cutoff\n"
        "  - A strong project portfolio can compensate for a lower CGPA\n"
        "  - Consistency matters more than one stellar semester\n"
        "  - Some PSUs and government jobs strictly require 60%+ or 6.5+ CGPA"
    ],
    "higher_studies": [
        "🎓 Higher studies (MS/MBA/MTech):\n"
        "  - For MS abroad: Focus on GRE, TOEFL/IELTS, LORs, and SOP\n"
        "  - For GATE: Start preparing from 3rd year onwards\n"
        "  - Research experience and publications strengthen MS applications\n"
        "  - MBA: CAT/GMAT prep + work experience (for top IIMs)"
    ],
    "projects": [
        "🛠️ Project ideas for CS students:\n"
        "  - ML: Image classifier, sentiment analyzer, recommendation system\n"
        "  - Web: Full-stack app with React + Node or Django\n"
        "  - Mobile: Flutter or React Native app\n"
        "  - Systems: Build a mini shell, HTTP server, or database\n"
        "  - Tip: Pick something that solves a real problem you face!"
    ],
    "default": [
        "Hmm, I'm not sure about that one. Try asking about: study tips, exams, internships, resume, placements, coding, projects, CGPA, or mental health!",
        "I didn't quite get that. I can help with topics like: study tips, time management, internships, resume, coding, or placement prep!",
        "That's outside my knowledge! Ask me about student life topics like exams, internships, projects, or mental health 😊"
    ]
}

# ─────────────────────────────────────────────
#  PATTERN MATCHING RULES
# ─────────────────────────────────────────────

PATTERNS = [
    (r"\b(hi|hello|hey|howdy|sup|good morning|good evening|good afternoon)\b", "greeting"),
    (r"\b(bye|goodbye|see you|take care|exit|quit|cya)\b", "farewell"),
    (r"\b(thanks|thank you|thx|ty|tysm|grateful)\b", "thanks"),
    (r"\b(study|studying|how to study|study tips|concentration|focus|memorize)\b", "study_tips"),
    (r"\b(exam|test|quiz|finals|midterm|prepare for exam|exam tips|revision)\b", "exam_tips"),
    (r"\b(time management|schedule|productive|productivity|plan|organize|deadline)\b", "time_management"),
    (r"\b(internship|intern|apply|job search|internshala|off campus)\b", "internship"),
    (r"\b(resume|cv|curriculum vitae|portfolio|cover letter)\b", "resume"),
    (r"\b(placement|campus placement|interview|hr round|technical round|on campus)\b", "placement"),
    (r"\b(coding|programming|dsa|data structures|algorithms|leetcode|competitive)\b", "coding"),
    (r"\b(mental health|stress|anxiety|burnout|overwhelmed|tired|motivation|depressed)\b", "mental_health"),
    (r"\b(cgpa|gpa|marks|grades|percentage|backlogs)\b", "cgpa"),
    (r"\b(ms|masters|phd|gate|mba|higher studies|abroad|gre|gmat|toefl)\b", "higher_studies"),
    (r"\b(project|projects|project idea|build something|portfolio project)\b", "projects"),
]

# ─────────────────────────────────────────────
#  CORE LOGIC
# ─────────────────────────────────────────────

def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    # Check each pattern
    for pattern, intent in PATTERNS:
        if re.search(pattern, text):
            return random.choice(RESPONSES[intent])

    # Default fallback
    return random.choice(RESPONSES["default"])


def get_time_greeting() -> str:
    hour = datetime.now().hour
    if hour < 12:
        return "Good morning"
    elif hour < 17:
        return "Good afternoon"
    else:
        return "Good evening"


# ─────────────────────────────────────────────
#  MAIN CHAT LOOP
# ─────────────────────────────────────────────

def main():
    print("=" * 55)
    print("       🎓 StudyBot - College Student Assistant")
    print("=" * 55)
    print(f"{get_time_greeting()}! I'm StudyBot, your college helper.")
    print("Ask me about: study tips, exams, internships, resume,")
    print("placements, coding, projects, CGPA, mental health & more!")
    print("Type 'quit' or 'bye' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                print("Bot: Please type something! I'm here to help. 😊\n")
                continue

            response = get_response(user_input)
            print(f"\nBot: {response}\n")

            # Exit condition
            if re.search(r"\b(bye|goodbye|exit|quit|see you|cya)\b", user_input.lower()):
                break

        except KeyboardInterrupt:
            print("\n\nBot: Goodbye! Good luck with your studies! 👋")
            break


if __name__ == "__main__":
    main()