from django.shortcuts import render, redirect, get_object_or_404
from .models import Quiz, Question, Answer, UserSubmission, UserAnswer


# HOME PAGE (Shows events + quiz card)
def home(request):
    return render(request, "home.html")   # unchanged frontend


# QUIZ LIST PAGE
def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, "quiz_list.html", {"quizzes": quizzes})


# START QUIZ – AUTO LOAD QUESTIONS + OPTIONS
def start_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = Question.objects.filter(quiz=quiz)
    return render(request, "start_quiz.html", {"quiz": quiz, "questions": questions})


# SUBMIT QUIZ
def submit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = Question.objects.filter(quiz=quiz)

    if request.method != "POST":
        return redirect("start_quiz", quiz_id=quiz_id)

    username = request.POST.get("user_name")
    submission = UserSubmission.objects.create(quiz=quiz, user_name=username, score=0)

    score = 0

    for q in questions:
        selected_answer = request.POST.get(str(q.id))
        if selected_answer:
            ans = Answer.objects.get(id=selected_answer)
            UserAnswer.objects.create(
                submission=submission,
                question=q,
                answer=ans,
                is_correct=ans.is_correct
            )
            if ans.is_correct:
                score += 1

    submission.score = score
    submission.save()

    return redirect("quiz_result", submission_id=submission.id)


# QUIZ RESULT
def quiz_result(request, submission_id):
    submission = get_object_or_404(UserSubmission, id=submission_id)
    answers = UserAnswer.objects.filter(submission=submission)

    return render(request, "quiz_result.html", {
        "submission": submission,
        "answers": answers
    })

from .models import Event 
def events(request):
    events = Event.objects.all()  # Get all events from DB
    return render(request, 'events.html', {'events': events})

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# ============================
# USER REGISTRATION
# ============================
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate

def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        # ===========================
        # VALIDATION CHECKS
        # ===========================

        if not username or not email or not password or not confirm_password:
            messages.error(request, "All fields are required!")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        if len(password) < 6:
            messages.error(request, "Password must be at least 6 characters!")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("register")

        # ===========================
        # USER CREATION
        # ===========================
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            user.save()

        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect("register")

        messages.success(request, "Registration successful! Please login.")
        
        # OPTIONAL → Auto Login after register
        # user = authenticate(request, username=username, password=password)
        # if user:
        #     login(request, user)
        #     return redirect("home")

        return redirect("login")

    return render(request, "register.html")



# ============================
# USER LOGIN
# ============================
def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username").strip()
        password = request.POST.get("password")

        # VALIDATION
        if not username or not password:
            messages.error(request, "Please enter both fields!")
            return redirect("login")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, "Login Successful!")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password!")
            return redirect("login")

    return render(request, "login.html")


# ============================
# USER LOGOUT
# ============================
def logout_user(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("login")
