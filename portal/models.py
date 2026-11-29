from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    semester = models.CharField(max_length=50)
    color = models.CharField(max_length=20)
    credits = models.IntegerField(default=4)
    instructor = models.CharField(max_length=100)
    grade = models.CharField(max_length=5, default='N/A')

    def __str__(self):
        return self.name