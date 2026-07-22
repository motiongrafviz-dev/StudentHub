from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .forms import LoginInputs,Searched_posts,CommentsFrom
from client_main_page.views import index_main
from client_main_page.models import Advertisement,Category,Pagination,Enumerative
from .models import *


def index(request):
    count = 0
    list_of_my_etnumerative = []
    
    posts = Advertisement.objects.all()[0:3]
    categorys = Category.objects.all()
    searched_posts = Searched_posts(request.POST)
    my_pagination = Pagination.objects.filter(name=request.user.username)

    enumerative = Enumerative.objects.all()
    my_etnumerative = Enumerative.objects.filter(name=request.user.username)
    for i in my_etnumerative:
        for ie in i.enumerative:
            list_of_my_etnumerative.append(ie)

    list_of_my_etnumerative = Advertisement.objects.filter(name__in=list_of_my_etnumerative)
    print(list_of_my_etnumerative)
    if not my_pagination:
        Pagination.objects.create(name=request.user.username,post_count=0,post_lenght=3,count=0)
    minus = request.POST.get("minus")
    plus = request.POST.get("Plus")



    for i in my_pagination:
        if minus and i.count != 0:
            print("minus")
            i.post_count -= 3
            i.post_lenght -= 3
            i.count -= int(minus)
        if plus:
            print("plus")
            i.post_count += 3
            i.post_lenght += 3
            i.count += int(plus)
        count = i.count
        i.save()

        print(i.post_count, i.post_lenght)
        posts = Advertisement.objects.all()[i.post_count:i.post_lenght]
        print(posts)

    return render(request, "app_start/index.html", {"posts":posts, "searched_posts":searched_posts, "categorys":categorys, "count":count, "list_of_my_etnumerative": list_of_my_etnumerative, "my_etnumerative":my_etnumerative})




def sort_by_date(request):
    count = 0
    posts = Advertisement.objects.all()[0:3]
    the_post = Advertisement.objects.all().order_by("date_of_post")
    categorys = Category.objects.all()
    searched_posts = Searched_posts(request.POST)
    my_pagination = Pagination.objects.filter(name=request.user.username)
    for i in my_pagination:
        count = i.count

    return render(request, "app_start/index.html", {
        "the_post":the_post,
        "searched_posts":searched_posts,
        "categorys":categorys,
        "count":count,
        "posts":posts,
            })



def sort_by_price(request):
    count = 0
    posts = Advertisement.objects.all()[0:3]
    the_post = Advertisement.objects.all().order_by("price")
    categorys = Category.objects.all()
    searched_posts = Searched_posts(request.POST)
    my_pagination = Pagination.objects.filter(name=request.user.username)
    for i in my_pagination:
        count = i.count

    return render(request, "app_start/index.html", {
        "the_post":the_post,
        "searched_posts":searched_posts,
        "categorys":categorys,
        "count":count,
        "posts":posts,
            })







def registere(request):
    message = ""

    login_inputs = LoginInputs(request.POST)
    if request.method == "POST":
        login_inputs = LoginInputs(request.POST)
        if login_inputs.is_valid():
            username = login_inputs.cleaned_data["username"]
            email = login_inputs.cleaned_data["email"]
            password = login_inputs.cleaned_data["password"]

            
            if User.objects.filter(username=username):
                message = "there is user with same username please change it."
                return redirect("register")
                
            else:
                print(username)
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                )

                login(request, user)

                return redirect("index")

    return render(request, "app_start/register.html", {"message":message, "login_inputs":login_inputs})

def logine(request):
    message = ""

    login_inputs = LoginInputs(request.POST)
    if request.method == "POST":
        login_inputs = LoginInputs(request.POST)
        if login_inputs.is_valid():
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


def comment(request):
    my_comments = ""
    the_id_of_post = request.POST.get("comment_page")
    the_one_post = Advertisement.objects.filter(id=the_id_of_post).first()
    comments = Comments.objects.filter(post_name=the_one_post.name)

    comments_form = CommentsFrom(request.POST)
    if request.method == "POST":
        comments_form = CommentsFrom(request.POST)
        if comments_form.is_valid():

            the_text_of_comment = comments_form.cleaned_data["the_text_of_comment"]
            if not comments:
                Comments.objects.create(post_name=the_one_post.name, comment={})
            
            for i in comments:
                if not i.comment:
                    i.comment[the_text_of_comment] = request.user.username
                    i.save()
                    return render(request, "app_start/Comments.html", {
                    "the_one_post":the_one_post,
                    "comments_form":comments_form,
                        "my_comments":my_comments})
                for ie,v in i.comment.items():
                    if not the_text_of_comment in ie:
                        i.comment[the_text_of_comment] = request.user.username
                        i.save()
                    my_comments = Comments.objects.filter(comment__has_key=v)
                    
    
    return render(request, "app_start/Comments.html", {
    "the_one_post":the_one_post,
    "comments_form":comments_form,
        "my_comments":my_comments})





def post_details(request, slug):
    post = get_object_or_404(Advertisement, slug=slug)
    the_id_of_post = request.POST.get("one_post")
    the_one_post = Advertisement.objects.filter(id=the_id_of_post).first()
    if_yours_post = Advertisement.objects.filter(id=the_id_of_post, athour=request.user.username).first()
    count_views = CountViews.objects.filter(posts_name=the_one_post.name)
    comments = Comments.objects.filter(post_name=the_one_post.name)
    if not count_views:
        CountViews.objects.create(views=1, posts_name=the_one_post.name)
    
    for i in count_views:
        i.views += 1
        i.save()


    return render(request, "app_start/see_one_post.html", {"the_one_post":the_one_post, "if_yours_post":if_yours_post, "post":post, "comments":comments, "count_views":count_views})




def delete_enumerative(request, name_of_post):
    count = 0




    searched_posts = Searched_posts(request.POST)
    my_pagination = Pagination.objects.filter(name=request.user.username)
    etnumerative = Enumerative.objects.all()
    posts = Advertisement.objects.all()[0:3]
    categorys = Category.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    my_etnumerative = Enumerative.objects.filter(name=request.user.username)

    for i in my_pagination:
        count = i.count

    for i in my_etnumerative:
        if name_of_post in i.enumerative:
            i.enumerative.remove(name_of_post)
            i.save()

    return render(request, "app_start/index.html", {
        "posts":posts,
        "my_posts":my_posts,
        "etnumerative":etnumerative,
        "posts":posts,
        'searched_posts':searched_posts,
        "count":count,
        "categorys":categorys,})




def add_to_enumerative(request, name_of_post):
    list_of_my_etnumerative = []
    count = 0

    searched_posts = Searched_posts(request.POST)
    my_pagination = Pagination.objects.filter(name=request.user.username)
    the_id_of_post = request.POST.get("one_post")
    the_one_post = Advertisement.objects.filter(id=the_id_of_post).first()
    if_yours_post = Advertisement.objects.filter(id=the_id_of_post, athour=request.user.username).first()
    etnumerative = Enumerative.objects.all()
    posts = Advertisement.objects.all()[0:3]
    categorys = Category.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    my_etnumerative = Enumerative.objects.filter(name=request.user.username)

    for i in my_pagination:
        count = i.count

    if not my_etnumerative:
        Enumerative.objects.create(name=request.user.username, enumerative=[])
    for i in my_etnumerative:
        if not name_of_post in i.enumerative:
            i.enumerative.append(name_of_post)
            i.save()
    for iee in my_etnumerative:
        for ie in iee.enumerative:
            list_of_my_etnumerative.append(ie)
    list_of_my_etnumerative = Advertisement.objects.filter(name__in=list_of_my_etnumerative)
    print(list_of_my_etnumerative)
    if if_yours_post:
        return render(request, "app_start/see_one_post.html", {
        "posts":posts,
        "my_posts":my_posts,
        "etnumerative":etnumerative,
        "the_one_post":the_one_post,
        "if_yours_post":if_yours_post,
        "posts  ":posts})
    return render(request, "app_start/index.html", {
        "posts":posts,
        "my_posts":my_posts,
        "etnumerative":etnumerative,
        "the_one_post":the_one_post,
        "if_yours_post":if_yours_post,
        "posts":posts,
        'searched_posts':searched_posts,
        "count":count,
        "categorys":categorys,})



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



def sort_by_category(request):
    categorys = Category.objects.all()
    searched_posts = Searched_posts(request.GET)
    posts = Advertisement.objects.all()
    name_of_category = request.POST.get("name_of_category")
    the_posts_on_category = Advertisement.objects.filter(category__name_of_category=name_of_category)

    return render(request, "app_start/index.html",{
    "posts":posts,
    "searched_posts":searched_posts,
    "categorys":categorys,
    "the_posts_on_category":the_posts_on_category
    })

