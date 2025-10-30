from django.db import models

# Create your models here.
class Pesel(models.Model):
    number=models.CharField(max_length=11,unique=True)