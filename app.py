from flask import Flask, render_template, request, redirect, url_for, flash 
import mysql.connector
import os
import time
from dotenv import load_dotenv
from google import genai

app = Flask(__name__)

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

app.secret_key = "job-tracker-secret-key"

# Database connection
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

print("Database connected successfully!")

@app.route("/", methods=["GET", "POST"])  
def home():

    search = request.args.get("search", "")
    status = request.args.get("status", "")
    sort = request.args.get("sort", "newest")

    if request.method == "POST":
        company = request.form["company"]
        role = request.form["role"]
        location = request.form["location"]
        date = request.form["date"]
        status = request.form["status"]
        notes = request.form["notes"]

        cursor = db.cursor()

        query = """
        INSERT INTO applications
        (company, role, location, date_applied, status, notes)
        VALUES (%s, %s, %s, %s, %s, %s)"""

        values = (company, role, location, date, status, notes)

        cursor.execute(query, values)

        db.commit()

        cursor.close()

        flash("Application added successfully!", "success")

        return redirect(url_for("home"))

    cursor = db.cursor(dictionary=True)

    query = "SELECT * FROM applications WHERE 1=1"
    values = []

    if search:

        query += """
        AND (
        company LIKE %s
        OR role LIKE %s
        )
        """

        search_value = f"%{search}%"

        values.extend([
            search_value,
            search_value
        ])


    if status:

        query += " AND status = %s"

        values.append(status)

    if sort == "oldest":

        query += " ORDER BY date_applied ASC"

    elif sort == "company_az":

        query += " ORDER BY company ASC"

    elif sort == "company_za":

        query += " ORDER BY company DESC"

    else:

        query += " ORDER BY date_applied DESC"


    cursor.execute(query, values)


    applications = cursor.fetchall()


    cursor.execute("""
    SELECT
        COUNT(*) AS total,
        SUM(status = 'Applied') AS applied,
        SUM(status = 'Assessment') AS assessment,
        SUM(status = 'Interview') AS interview,
        SUM(status = 'Rejected') AS rejected,
        SUM(status = 'Selected') AS selected
    FROM applications
    """)

    stats = cursor.fetchone()

    cursor.close()

    return render_template("index.html", applications=applications, stats=stats, search=search, status=status, sort=sort)

@app.route("/delete/<int:id>")       
def delete_application(id):

    cursor = db.cursor()

    query = "DELETE FROM applications WHERE id = %s"

    cursor.execute(query, (id,))

    db.commit()

    cursor.close()

    flash("Application deleted successfully!", "success")

    return redirect(url_for("home"))

@app.route("/edit/<int:id>", methods=["GET", "POST"])     
def edit_application(id):

    cursor = db.cursor(dictionary=True)

    if request.method == "POST":

        company = request.form["company"]
        role = request.form["role"]
        location = request.form["location"]
        date = request.form["date"]
        status = request.form["status"]
        notes = request.form["notes"]

        query = """
        UPDATE applications
        SET company = %s, 
            role = %s, 
            location = %s, 
            date_applied = %s, 
            status = %s, 
            notes = %s
        WHERE id = %s
        """
        values = (company, role, location, date, status, notes, id)

        cursor.execute(query, values)

        db.commit()

        cursor.close()

        flash("Application updated successfully!", "success")

        return redirect(url_for("home"))

    cursor.execute(
        "SELECT * FROM applications WHERE id = %s", (id,)
    )

    application = cursor.fetchone()

    cursor.close()

    return render_template("edit.html", application=application,)

@app.route("/chat", methods=["POST"])
def chat():

    message = request.json.get("message", "").strip()

    if not message:
        return {
            "response": "Please type a message so I can help you."
        }

    prompt = f"""
        You are Jobbo, the AI career assistant inside JobJourney,
        a web-based job application tracker.

        Your role is to help users with their job search and career preparation.

        You can help with:
        - Job search strategies
        - Resume and application advice
        - Interview preparation
        - Technical interview preparation
        - Career guidance
        - Improving job-search habits
        - General questions about applying for jobs

        Keep your responses helpful, practical, encouraging, and easy to understand.

        IMPORTANT RESPONSE RULES:
        - Do not introduce yourself in every response.
        - Do not say "Hi, I'm Jobbo" or "I'm Jobbo, your AI career assistant"
          unless the user specifically asks who you are.
        - Answer the user's question directly.
        - Do not repeat the chatbot's welcome message.
        - Do not add unnecessary greetings before answering.
        - Do not pretend to know information about the user's applications unless
          that information is explicitly provided in the conversation.

        The user's message is:

        {message}
        """

    try:

        for attempt in range(3):

            try:

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                return {
                    "response": response.text
                }

            except Exception as error:

                print(f"Gemini attempt {attempt + 1} failed:", error)

                if attempt < 2:
                    time.sleep(2)
                else:
                    raise

    except Exception as error:

        print("Gemini error:", error)

        return {
            "response": "I'm having trouble connecting right now. Please try again in a moment. 😊"
        }, 503

if __name__ == "__main__":
    app.run(debug=True)