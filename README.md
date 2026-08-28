# JobJourney 🚀

JobJourney is a web-based job application tracker designed to help job seekers organize and manage their job applications in one place.

It allows users to add, edit, delete, search, filter, and sort job applications while tracking their application status and progress.

JobJourney also includes **Jobbo AI**, an AI-powered career assistant that can answer job-search and career-related questions.

---

## ✨ Features

### 📋 Job Application Tracking

- Add new job applications
- Edit existing applications
- Delete applications
- Track company, role, location, application date, status, and notes

### 🔎 Search & Filtering

- Search applications by company or role
- Filter applications by status
- Sort applications by:
  - Newest
  - Oldest
  - Company A–Z
  - Company Z–A

### 📊 Application Statistics

Track an overview of your applications, including:

- Total applications
- Applied
- Assessment
- Interview
- Rejected
- Selected

### 🤖 Jobbo AI

JobJourney includes an AI career assistant called **Jobbo AI**.

Jobbo can help with:

- Job-search questions
- Career-related questions
- Interview preparation
- General career guidance

The AI assistant is powered by Google's Gemini API.

### 🌙 Dark Mode

The application includes a dark mode for a more comfortable user experience.

---

## 🛠️ Tech Stack

**Frontend**

- HTML
- CSS
- Bootstrap
- JavaScript

**Backend**

- Python
- Flask

**Database**

- MySQL

**AI**

- Google Gemini API

**Tools**

- Git
- GitHub
- Visual Studio Code

---

## 📂 Project Structure

```text
JobJourney/
│
├── app.py
├── requirements.txt
├── .gitignore
│
└── templates/
    ├── index.html
    └── edit.html
```

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/Adithya180/JobJourney.git
cd JobJourney
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

On Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=your_database_host
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=your_database_name
```

> ⚠️ Never upload your `.env` file or expose your API keys and database credentials.

### 6. Run the application

```bash
python app.py
```

Then open the application in your browser:

```text
http://127.0.0.1:5000
```

## 🤖 Jobbo AI

Jobbo AI is the built-in AI career assistant in JobJourney.

It uses Google's Gemini API to provide helpful responses to job-search and career-related questions.

Jobbo can assist with:

- 💼 Job-search strategies
- 📝 Resume and application advice
- 🎤 Interview preparation
- 🎯 Career guidance
- 💡 General questions related to job searching

The chatbot is integrated into the JobJourney application using the Google GenAI Python SDK.

## 🔮 Future Improvements

- Personalized job recommendations
- AI-powered resume feedback
- Interview preparation tools
- Application reminders
- More detailed application analytics
- Job application deadline tracking
- Cloud deployment

## 👩‍💻 Author

**Adithya Nair**

B.Tech Computer Science & Engineering — Data Science

GitHub: https://github.com/Adithya180

---

⭐ Built as a personal project to make job searching more organized and manageable.