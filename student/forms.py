from django import forms
from .models import UserDetails, Course


class StudentForms(forms.ModelForm):
    class Meta:
        model = UserDetails
        fields = ["name", "fathername", "mothername", "phone", "email", "course", "grade"]


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["coursename", "fees"]
