from django.db import models
from django.contrib.auth.models import User

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = models.CharField(max_length=500)
    instructions = models.TextField(max_length=500)
    image = models.ImageField(upload_to='receipe_images')
    cuisine = models.CharField(max_length=500)
    Mealtype = models.CharField(max_length=500)

    def __str__(self):
        return self.name

class Review(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField()
