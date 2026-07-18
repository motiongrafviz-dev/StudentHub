from django.urls import path, re_path
from .views import *

urlpatterns = [
    path("", index, name="index"),
    path("register/", registere, name="register"),
    path("login/", logine, name="login"),
    path("logoute/", logoute, name="logoute"),
    path("post_details/", post_details, name="post_details"),  
    path("sort_posts/", sort_posts, name="sort_posts"),  



]