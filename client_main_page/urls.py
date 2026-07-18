from django.urls import path, re_path
from .views import *

urlpatterns = [
    path("", index_main, name="index_main"),
    path("create_post/", create_post, name="create_post"),
    path("edit_post/<int:ide>/", edit_post, name="edit_post"),
    path("delete_post/", delete_post, name="delete_post"),





]