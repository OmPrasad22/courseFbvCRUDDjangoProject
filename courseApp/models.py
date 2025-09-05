from django.db import models

# Create your models here.
class Courses(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()
    instructor = models.CharField(max_length=30)
    ratings = models.IntegerField()