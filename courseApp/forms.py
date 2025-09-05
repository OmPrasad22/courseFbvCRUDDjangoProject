from django import forms
from courseApp.models import Courses

class CourseForm(forms.ModelForm):
    class Meta:
        model = Courses
        fields = '__all__'