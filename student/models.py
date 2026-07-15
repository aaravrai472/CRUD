from django.db import models


# Create your models here.
class Users(models.Model):
    Username = models.CharField(max_length=200)
    Password = models.CharField(max_length=200)


class UserDetails(models.Model):
    name = models.CharField(max_length=255)
    fathername = models.CharField(max_length=255)
    mothername = models.CharField(max_length=255)
    phone = models.IntegerField()
    email = models.EmailField(max_length=255)
    course = models.IntegerField()
    grade = models.CharField(max_length=1)


class Course(models.Model):
    coursename = models.CharField(max_length=255)
    fees = models.IntegerField()
