from django.db import models
from django.contrib.auth.models import User



class CountViews(models.Model):
    views = models.SmallIntegerField()
    posts_name = models.CharField(max_length=100)


class Comments(models.Model):
    post_name = models.CharField(max_length=100)
    comment = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

