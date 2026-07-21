from django.urls import path, re_path
from .views import *

urlpatterns = [
    path("", index, name="index"),
    path("register/", registere, name="register"),
    path("login/", logine, name="login"),
    path("post_details/", post_details, name="post_details"),  
    path("sort_posts/", sort_posts, name="sort_posts"),  
    path("sort_by_category/", sort_by_category, name="sort_by_category"),  
    path("sort_by_date/", sort_by_date, name="sort_by_date"),  
    path("sort_by_price/", sort_by_price, name="sort_by_price"),  



]