from django.db import models
from user.models import *

# Create your models here.
class Course(models.Model):
    dept = models.ForeignKey(Department, related_name='course', on_delete=models.DO_NOTHING, blank=True, null=True)
    name = models.CharField(max_length=2000000000000000)
    code = models.CharField(max_length=2550000)

    def __str__(self):
        return f"{self.dept.name} - {self.name}"

class Topic(models.Model):
    course = models.ForeignKey(Course, related_name='topic', on_delete=models.CASCADE)
    name = models.CharField(max_length=2000000000000000)
    code = models.CharField(max_length=2550000)

    def __str__(self):
        return self.name

class Outline(models.Model):
    topic = models.ForeignKey(Topic, related_name='outline', on_delete=models.CASCADE)
    title = models.CharField(max_length=2000000000000000)
    content = models.TextField()

    def __str__(self):
        return f"{self.course.name} - {self.title}"

class Feedback(models.Model):
    outline = models.ForeignKey(Outline, related_name='feedback', on_delete=models.CASCADE)
    name = models.CharField(max_length=200000000000)
    content = models.TextField()

    def __str__(self):
        return f"Feedback on {self.outline.title} by {self.name}"

# class StudyTracker(models.Model):
#     pass

# class PerformanceTracker(models.Model):
#     pass

# class StudyGroup(models.Model):
#     pass

# class StudyGroupUser(models.Model):
#     pass
