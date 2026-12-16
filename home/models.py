from django.db import models

# Create your models here.
class Registration(models.Model):
    name=models.CharField(max_length=32)
    phone=models.PositiveIntegerField(unique=True)
    email=models.EmailField(unique=True)
