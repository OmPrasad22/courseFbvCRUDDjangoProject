from django.urls import path
from courseApp import views

urlpatterns = [
    path('', views.index),
    path('updateCourse/<int:id>', views.updateCourse),
    path('addCourse/', views.addCourse),
    path('deleteCourse/<int:id>', views.deleteCourse)
]
