from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    contact = models.CharField(max_length=15)

    course = models.CharField(max_length=100)

    fees = models.IntegerField()

    def __str__(self):
        return self.name