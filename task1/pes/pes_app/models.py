from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.
class Plik(models.Model):
    #name=models.CharField(max_length=60)
    #description=models.TextField()
    media=models.FileField(null=True,blank=True,
    validators=[FileExtensionValidator(['txt'])]
    )