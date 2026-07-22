from django.db import models
from django.contrib.auth.models import User
class Category(models.Model):
    name_of_category = models.CharField(max_length=100)
    def __str__(self):
        return self.name_of_category

class Advertisement(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(max_length=400)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    athour = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    city = models.CharField(max_length=60)
    image = models.CharField(max_length=1000)
    contac_information = models.SmallIntegerField()
    status = models.BooleanField()
    date_of_post = models.DateTimeField(auto_now_add=True)


class SureTo(models.Model):
    sure_delete_post = models.IntegerField()

class Pagination(models.Model):
    name = models.CharField(max_length=100)
    post_count = models.IntegerField()
    post_lenght = models.IntegerField()
    count = models.DecimalField(max_digits=5, decimal_places=2)


class Enumerative(models.Model):
    name = models.CharField()
    enumerative = models.JSONField()
    
