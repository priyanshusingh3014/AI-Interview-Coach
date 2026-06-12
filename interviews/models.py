# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class InterviewSession(models.Model):
    ROLE_CHOICES = [
        ('Python Developer', 'Python Developer'),
        ('Django Developer', 'Django Developer'),
        ('Full Stack Developer', 'Full Stack Developer'),
        ('Data Analyst', 'Data Analyst'),
        ('Frontend Developer', 'Frontend Developer'),
        ('Backend Developer', 'Backend Developer'),
        ('Java Developer', 'Java Developer'),
        ('JavaScript Developer', 'JavaScript Developer'),
        ('React Developer', 'React Developer'),
        ('Node.js Developer', 'Node.js Developer'),
        ('MERN Stack Developer', 'MERN Stack Developer'),
        ('Machine Learning Engineer', 'Machine Learning Engineer'),
        ('AI Engineer', 'AI Engineer'),
        ('Data Scientist', 'Data Scientist'),
        ('SQL Developer', 'SQL Developer'),
        ('DevOps Engineer', 'DevOps Engineer'),
        ('Cloud Engineer', 'Cloud Engineer'),
        ('Cybersecurity Analyst', 'Cybersecurity Analyst'),
        ('Software Tester', 'Software Tester'),
        ('QA Automation Engineer', 'QA Automation Engineer'),
        ('Mobile App Developer', 'Mobile App Developer'),
        ('Android Developer', 'Android Developer'),
        ('UI UX Designer', 'UI UX Designer'),
        ('Business Analyst', 'Business Analyst'),
        ('Product Manager', 'Product Manager'),
    ]

    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Moderate'),
        ('Hard', 'Hard'),
    ]

    INTERVIEW_MODE_CHOICES = [
        ('Technical', 'Technical'),
        ('Scenario', 'Scenario'),
        ('HR', 'HR'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=100, choices=ROLE_CHOICES)
    interview_mode = models.CharField(
        max_length=30,
        choices=INTERVIEW_MODE_CHOICES,
        default='Technical',
    )
    difficulty = models.CharField(max_length=50, choices=DIFFICULTY_CHOICES)
    total_questions = models.IntegerField(default=5)
    current_question = models.IntegerField(default=0)
    total_score = models.IntegerField(default=0)
    completed = models.BooleanField(default=False)
    final_report = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def average_score(self):
        questions = self.questions.exclude(user_answer="")
        if not questions.exists():
            return 0
        return round(sum(q.score for q in questions) / questions.count(), 1)

    def progress_percent(self):
        if self.total_questions == 0:
            return 0
        return min(round((self.current_question / self.total_questions) * 100), 100)

    def average_percent(self):
        return min(round(self.average_score() * 10), 100)

    def __str__(self):
        return f"{self.user.username} - {self.role}"


class InterviewQuestion(models.Model):
    session = models.ForeignKey(
        InterviewSession,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    question = models.TextField()
    expected_answer = models.TextField(blank=True)
    user_answer = models.TextField(blank=True)
    score = models.IntegerField(default=0)
    feedback = models.TextField(blank=True)
    better_answer = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def score_percent(self):
        return min(max(self.score * 10, 0), 100)

    def score_label(self):
        if self.score >= 8:
            return "Excellent"
        if self.score >= 6:
            return "Good"
        if self.score >= 4:
            return "Needs Practice"
        return "Revise Again"

    def score_class(self):
        if self.score >= 8:
            return "score-high"
        if self.score >= 6:
            return "score-mid"
        if self.score >= 4:
            return "score-low"
        return "score-danger"

    def score_hint(self):
        if self.score >= 8:
            return "Strong concept clarity. Keep practicing with examples."
        if self.score >= 6:
            return "Good base. Add more exact terms and practical examples."
        if self.score >= 4:
            return "Partially correct. Review the concept and explain in more detail."
        return "Weak answer. Revise the topic before the next mock round."

    def __str__(self):
        return self.question[:60]
