from django.shortcuts import render,redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .forms import LoginInputs,Searched_posts
from client_main_page.views import index_main
from client_main_page.models import Advertisement
def index(request):
    searched_posts = Searched_posts(request.POST)
    posts = Advertisement.objects.all()
    return render(request, "app_start/index.html", {"posts":posts, "searched_posts":searched_posts})


def registere(request):
    message = ""
    print("first")
    login_inputs = LoginInputs(request.POST)
    if request.method == "POST":
        print("second")
        login_inputs = LoginInputs(request.POST)
        if login_inputs.is_valid():
            print("third")
            username = login_inputs.cleaned_data["username"]
            email = login_inputs.cleaned_data["email"]
            password = login_inputs.cleaned_data["password"]

            
            if User.objects.filter(username=request.user.username):
                message = "there is user with same username please change it."
                print(message)
                return redirect("register")
                
            else:
                print(username)
                User.objects.create_user(
                username=username,
                email=email,
                password=password,
                )
                login(request)

                return redirect("index")

    return render(request, "app_start/register.html", {"message":message, "login_inputs":login_inputs})

def logine(request):
    message = ""
    print("first")
    login_inputs = LoginInputs(request.POST)
    if request.method == "POST":
        print("second")
        login_inputs = LoginInputs(request.POST)
        if login_inputs.is_valid():
            print("third")
            username = login_inputs.cleaned_data["username"]
            password = login_inputs.cleaned_data["password"]
            email = login_inputs.cleaned_data["email"]


            user = authenticate(
                request,
                username=username,
                password=password,
            )

            if user is not None:
                login(request, user)
                print("worked")
                return index_main(request)
            else:
                message = "password or username is incorrect"
                print(message)
    return render(request, "app_start/login.html", {"message":message, "login_inputs":login_inputs})



def logoute(request):
    logout(request)
    return redirect("index")



def post_details(request):
    the_id_of_post = request.POST.get("one_post")
    the_one_post = Advertisement.objects.filter(id=the_id_of_post).first()
    if_yours_post = Advertisement.objects.filter(id=the_id_of_post, athour=request.user.username).first()
    return render(request, "app_start/see_one_post.html", {"the_one_post":the_one_post, "if_yours_post":if_yours_post})



def sort_posts(request):
    the_post = ""
    posts = Advertisement.objects.all()
    searched_posts = Searched_posts(request.GET)
    if request.method == "GET":
        searched_posts = Searched_posts(request.GET)
        if searched_posts.is_valid():
            the_searched_post = searched_posts.cleaned_data["the_post"]
            for i in posts:
                if i.name.lower() == the_searched_post.lower():
                    the_post = Advertisement.objects.filter(name=i.name)
    return render(request, "app_start/index.html",{"posts":posts, "searched_posts":searched_posts, "the_post":the_post})


