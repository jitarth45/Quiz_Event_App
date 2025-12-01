# 🎯 Quiz & Event Management System

A powerful and user-friendly Django-based web application for managing quizzes, events, and user results with a clean and modern interface.


# 📑 Table of Contents

🔹 Overview

🔹 Features

🔹 Tech Stack

🔹 Project Structure

🔹 Installation

🔹 Usage

🔹 Models

🔹 Future Improvements

🔹 Contributing

# 🔵 Overview

The Quiz & Event Management System helps institutions and organizations create quizzes, manage events, and analyze user performance.
It is designed with a mobile-friendly UI, making navigation smooth and intuitive.

# ✨ Features
## 🧠 Quiz Module

✔️ Create and manage MCQ 

✔️ Auto evaluation & score calculation

✔️ Store every user response

✔️ Clean quiz-taking UI

✔️ Detailed results page

## 🎉 Event Module

📌 Create events with:

Name

Date

Location

Category

Description

## 🗂️ Filter and list events

🎨 Fully responsive UI

🛠️ Tech Stack
Layer	Technology
Backend	Python, Django 5.x
Database	SQLite3
Frontend	HTML, CSS, TailwindCSS, JS
Version Control	Git & GitHub
📁 Project Structure
```
  QuizProject/
  │── manage.py
  │── db.sqlite3
  │── README.md
  │
  ├── QuizProject/
  │   ├── settings.py
  │   ├── urls.py
  │   └── wsgi.py
  │
  └── quiz_app/
      ├── models.py
      ├── views.py
      ├── urls.py
      ├── admin.py
      ├── migrations/
      └── templates/
          ├── quiz_list.html
          ├── quiz_attempt.html
          ├── quiz_result.html
          ├── event_list.html
          ├── start_quiz.html
```

# ⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/Quiz_Event_App.git
cd Quiz_Event_App

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Apply Migrations
python manage.py makemigrations
python manage.py migrate

4️⃣ Run Server
python manage.py runserver


🟩 Access the app at:
http://127.0.0.1:8000/

# 🚀 Usage
▶️ Start a Quiz

Go to Quiz List

Select a quiz

Click Start Quiz

Answer the questions

Submit to view results

# 📅 Manage Events

Navigate to Events Page

Browse events

View details like:

📍 Location

📅 Date

📝 Description

🏷️ Category

# 🗄️ Models Overview
## 🧠 Quiz Models
Model	Description
Quiz	Quiz container
Question	Quiz questions
Option	MCQ options
Submission	User submissions
UserAnswer	User-selected answers
## 🎯 Event Models
Model	Description
EventCategory	Event types
Event	Complete event details
Location	Event venue info
# 🚧 Future Improvements

 Add user authentication

 Add leaderboard

 Add quiz timer

 Add event registration system

 Add certificate generation

# 🤝 Contributing

Contributions are welcome!
Feel free to open issues or submit pull requests.

# 📜 License

This project is licensed under the MIT License.
