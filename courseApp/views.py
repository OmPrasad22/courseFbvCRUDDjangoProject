from django.shortcuts import render, redirect
from courseApp.models import Courses
from courseApp.forms import CourseForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth import logout

# Create your views here.
@login_required
def addCourse(request):
    form = CourseForm()
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request, 'courseApp/addCourse.html', {'form':form})

@login_required
def index(request):
    courses = Courses.objects.all()
    return render(request, 'courseApp/index.html', {'courses':courses})

@login_required
def updateCourse(request, id):
    course = Courses.objects.get(id=id)
    form = CourseForm(instance=course)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
        return redirect('/')
    return render(request, 'courseApp/updateCourse.html', {'form':form})

@login_required
@permission_required('courseApp.delete_courses')
def deleteCourse(request, id):
    course = Courses.objects.get(id=id)
    course.delete()
    return redirect('/')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('/')
    return render(request, 'registration/logout.html')