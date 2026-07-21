from django.urls import path, re_path
from .views import *

urlpatterns = [
    path("", index_main, name="index_main"),
    path("create_post/", create_post, name="create_post"),
    path("edit_post/<int:ide>/", edit_post, name="edit_post"),
    path("delete_post/", delete_post, name="delete_post"),
    path("logoute/", logoute, name="logoute"),
    path("sure_delete_post/<str:answer>/", sure_delete_post, name="sure_delete_post"),
    path("sure_logoute/<str:answer>/", sure_logoute, name="sure_logoute"),





]