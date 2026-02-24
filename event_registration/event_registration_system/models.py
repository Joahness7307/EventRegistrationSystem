from django.db import models

# Create your models here.
class Event(models.Model):
    AUDIENCE_CHOICES = [
        ('ALL', 'All'),
        ('SR_HIGH', 'Senior High Students'),
        ('COLLEGE', 'College Students'),
        ('TEACHER', 'Teachers'),
    ]

    SR_HIGH_STRANDS = [
        ('ABM', 'ABM'),
        ('TVL', 'TVL'),
        ('STEM', 'STEM'),
        ('HUMSS', 'HUMSS'),
    ]

    COLLEGE_DEPARTMENTS = [
        ('BSIT', 'Bachelor of Science in Information Technology'),
        ('BSHM', 'Bachelor of Science in Hospitality Management'),
        ('EDUCATION', 'Education (BEED, BSED, BPED)'),
        ('BSENTREP', 'Bachelor of Science in Entrepreneurship'),
    ]


    name = models.CharField(max_length=200)
    date = models.DateTimeField()  # includes time
    location = models.CharField(max_length=200)
    audience = models.CharField(max_length=10, choices=AUDIENCE_CHOICES, default='ALL')
    sr_high_strand = models.CharField(max_length=10, choices=SR_HIGH_STRANDS, blank=True, null=True)
    college_department = models.CharField(max_length=10, choices=COLLEGE_DEPARTMENTS, blank=True, null=True)

class Student(models.Model):
    STUDENT_LEVEL_CHOICES = [
        ('SR_HIGH', 'Senior High'),
        ('COLLEGE', 'College'),
    ]

    name = models.CharField(max_length=100)
    level = models.CharField(max_length=10, choices=STUDENT_LEVEL_CHOICES)
    department = models.CharField(max_length=100, blank=True, null=True)  # only for college students
    strand = models.CharField(max_length=10, blank=True, null=True)       # only for senior high students

class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)