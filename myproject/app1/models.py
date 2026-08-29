from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    usertype=models.CharField(max_length=50)

class Course(models.Model):
    title = models.CharField(max_length=120)
    code = models.CharField(max_length=30, unique=True)

class Teacher(models.Model):
    teacher_id=models.ForeignKey(User,on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    address=models.CharField(max_length=100,blank=False,null=False,verbose_name="ADDRESS")
    ph_no=models.IntegerField(blank=False,null=False,verbose_name="PHONE NUMBER")
    salary=models.IntegerField(blank=False,null=False,verbose_name="SALARY")
    experience=models.IntegerField(blank=False,null=False,verbose_name="EXPERIENCE")

class Student(models.Model):
    student_id=models.ForeignKey(User,on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    address=models.CharField(max_length=100,blank=False,null=False,verbose_name="ADDRESS")
    ph_no=models.IntegerField(blank=False,null=False,verbose_name="PHONE NUMBER")
    guardian=models.CharField(max_length=50,blank=False,null=False,verbose_name="GUARDIAN")


