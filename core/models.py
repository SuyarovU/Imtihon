from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField()
    director = models.CharField()
    genre = models.CharField()
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    description = models.TextField()

    