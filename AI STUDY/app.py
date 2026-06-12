from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai
import os

# Load API Key
load_dotenv()

app = Flask(__name__)

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

@app.route("/", methods=["GET", "POST"])
def index():

    result = ""

    if request.method == "POST":

        topic = request.form.get("topic", "").strip()

        if topic:

            prompt = f"""
You are an expert VTU engineering professor.

Explain the topic "{topic}" in a student-friendly manner.

Generate the response in the following format:

====================================
1. 5-MARK ANSWER
====================================

Provide an exam-oriented answer.

====================================
2. 10-MARK DETAILED ANSWER
====================================

Provide a detailed explanation with headings and bullet points.

====================================
3. REAL WORLD EXAMPLE
====================================

Provide at least one practical example.

====================================
4. DIAGRAM / FLOWCHART
====================================

Create a neat ASCII diagram whenever possible.

Example:

+------------+
|   User     |
+------------+
       |
       v
+------------+
| Application|
+------------+
       |
       v
+------------+
|    DBMS    |
+------------+
       |
       v
+------------+
| Database   |
+------------+

====================================
5. IMPORTANT KEYWORDS
====================================

List 5 important keywords.

====================================
6. VIVA QUESTIONS
====================================

Generate 5 viva questions with answers.

Rules:
- Use simple language.
- Suitable for engineering exams.
- Always provide examples.
- Always provide a diagram if applicable.
"""

            try:

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                result = response.text

            except Exception as e:

                result = f"Error: {str(e)}"

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)