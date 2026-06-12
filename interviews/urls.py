from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("register/", views.register_view, name="register"),
    path("start-interview/", views.start_interview, name="start_interview"),
    path("interview/<int:session_id>/", views.interview, name="interview"),
    path("question-result/<int:question_id>/", views.question_result, name="question_result"),
    path("report/<int:session_id>/", views.report, name="report"),
    path("history/", views.history, name="history"),
]
