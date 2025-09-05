from django.shortcuts import render, redirect
from courseApp.models import Courses
from courseApp.forms import CourseForm

# Create your views here.
def addCourse(request):
    form = CourseForm()
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request, 'courseApp/addCourse.html', {'form':form})

def index(request):
    courses = Courses.objects.all()
    return render(request, 'courseApp/index.html', {'courses':courses})


def updateCourse(request, id):
    course = Courses.objects.get(id=id)
    form = CourseForm(instance=course)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request, 'courseApp/updateCourse.html', {'form':form})

def deleteCourse(request, id):
    course = Courses.objects.get(id=id)
    course.delete()
    return redirect('/')