from django.db import models

# Create your models here.

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = models.TextField()
    steps = models.TextField()
    time = models.IntegerField()   # in minutes
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.name