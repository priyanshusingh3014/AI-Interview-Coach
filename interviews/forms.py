from django import forms
from .models import InterviewSession, InterviewQuestion

class StartInterviewForm(forms.ModelForm):
    class Meta:
        model = InterviewSession
        fields = ['role', 'interview_mode', 'difficulty', 'total_questions']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-control', 'data-role-select': 'true'}),
            'interview_mode': forms.RadioSelect(attrs={'class': 'mode-radio-input'}),
            'difficulty': forms.Select(attrs={'class': 'form-control'}),
            'total_questions': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 3,
                'max': 10,
            }),
        }

    def clean_total_questions(self):
        total_questions = self.cleaned_data['total_questions']
        if total_questions < 3 or total_questions > 10:
            raise forms.ValidationError('Choose between 3 and 10 questions.')
        return total_questions

class AnswerForm(forms.ModelForm):
    class Meta:
        model = InterviewQuestion
        fields = ['user_answer']
        widgets = {
            'user_answer': forms.Textarea(attrs={
                'rows': 6,
                'class': 'form-control answer-box',
                'placeholder': 'Type your answer here...'
            })
        }

    def clean_user_answer(self):
        user_answer = self.cleaned_data['user_answer'].strip()
        if len(user_answer.split()) < 4:
            raise forms.ValidationError('Please write a little more detail before submitting.')
        return user_answer
