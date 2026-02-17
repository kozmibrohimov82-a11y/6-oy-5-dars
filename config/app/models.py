from django.db import models

# Create your models here.
class Course(models.Model):
    name=models.CharField(max_length=255)
    price=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return self.name

class Student(models.Model):
    full_name=models.CharField(max_length=255)
    birth_year=models.DecimalField(max_digits=4,decimal_places=0)
    phone_number=models.CharField(max_length=14)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)

    def __str__(self):
        return self.full_name

