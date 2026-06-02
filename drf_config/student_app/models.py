from django.db import models

# Create your models here.

#model -->serializer--> view--> template
class StudentModel(models.Model):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=20)
    phone=models.CharField(max_length=13)