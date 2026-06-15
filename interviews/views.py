# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .models import InterviewSession, InterviewQuestion
from .forms import StartInterviewForm, AnswerForm
from .ai_service import generate_question, evaluate_answer, generate_final_report

def home(request):
    return render(request, "interviews/home.html")

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

@login_required
def dashboard(request):
    all_sessions = InterviewSession.objects.filter(user=request.user).order_by("-created_at")
    sessions = all_sessions[:5]
    completed_sessions = all_sessions.filter(completed=True)

    if completed_sessions.exists():
        average_score = round(
            sum(session.average_score() for session in completed_sessions) / completed_sessions.count(),
            1,
        )
    else:
        average_score = 0

    return render(request, "interviews/dashboard.html", {
        "sessions": sessions,
        "total_sessions": all_sessions.count(),
        "completed_sessions": completed_sessions.count(),
        "average_score": average_score,
    })

@login_required
def start_interview(request):
    if request.method == "POST":
        form = StartInterviewForm(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.user = request.user
            session.save()
            return redirect("interview", session_id=session.id)
    else:
        initial = {}
        selected_mode = request.GET.get("mode")
        valid_modes = dict(InterviewSession.INTERVIEW_MODE_CHOICES)
        if selected_mode in valid_modes:
            initial["interview_mode"] = selected_mode
        form = StartInterviewForm(initial=initial)

    return render(request, "interviews/start_interview.html", {"form": form})

@login_required
def interview(request, session_id):
    session = get_object_or_404(InterviewSession, id=session_id, user=request.user)

    if session.completed:
        return redirect("report", session_id=session.id)

    current = session.questions.filter(user_answer="").first()

    if not current:
        previous_questions = list(session.questions.values_list("question", flat=True))
        try:
            ai_question = generate_question(
                session.role,
                session.difficulty,
                previous_questions,
                session.interview_mode,
            )
        except RuntimeError as exc:
            messages.error(request, str(exc))
            return redirect("start_interview")

        current = InterviewQuestion.objects.create(
            session=session,
            question=ai_question["question"],
            expected_answer=ai_question["expected_answer"]
        )

    if request.method == "POST":
        form = AnswerForm(request.POST, instance=current)
        if form.is_valid():
            question = form.save(commit=False)
            result = evaluate_answer(
                question.question,
                question.expected_answer,
                question.user_answer
            )

            question.score = result["score"]
            question.feedback = result["feedback"]
            question.better_answer = result["better_answer"]
            question.save()

            session.current_question += 1
            session.total_score += question.score

            if session.current_question >= session.total_questions:
                session.completed = True
                session.final_report = generate_final_report(session)
                session.save()
                return redirect("question_result", question_id=question.id)

            session.save()
            return redirect("question_result", question_id=question.id)
    else:
        form = AnswerForm(instance=current)

    return render(request, "interviews/interview.html", {
        "session": session,
        "question": current,
        "form": form,
    })

@login_required
def report(request, session_id):
    session = get_object_or_404(InterviewSession, id=session_id, user=request.user)
    return render(request, "interviews/report.html", {"session": session})

@login_required
def question_result(request, question_id):
    question = get_object_or_404(
        InterviewQuestion,
        id=question_id,
        session__user=request.user,
    )

    if not question.user_answer:
        return redirect("interview", session_id=question.session.id)

    return render(request, "interviews/question_result.html", {
        "question": question,
        "session": question.session,
    })

@login_required
def history(request):
    sessions = InterviewSession.objects.filter(user=request.user).order_by("-created_at")
    completed_sessions = sessions.filter(completed=True)
    active_sessions = sessions.filter(completed=False)

    if completed_sessions.exists():
        average_score = round(
            sum(session.average_score() for session in completed_sessions) / completed_sessions.count(),
            1,
        )
    else:
        average_score = 0

    return render(request, "interviews/history.html", {
        "sessions": sessions,
        "total_sessions": sessions.count(),
        "completed_sessions": completed_sessions.count(),
        "active_sessions": active_sessions.count(),
        "average_score": average_score,
    })
