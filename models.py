from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    ingredients = models.ManyToManyField(Ingredient)
    title = models.CharField(max_length=200)
    calories = models.IntegerField()
    time = models.IntegerField()  # minutes
    description = models.TextField()

    def __str__(self):
        return self.title