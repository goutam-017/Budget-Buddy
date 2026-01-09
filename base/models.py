from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    date = models.DateField()

class Income(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    frequency = models.CharField(max_length=20)
    date = models.DateField()

class Budget(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.CharField(max_length=10)
    year = models.PositiveIntegerField()

class ProfileImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    uimage=models.ImageField(upload_to='uploads/',default='default.png',blank=True,null=True)