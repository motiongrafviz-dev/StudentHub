from django.shortcuts import render,redirect
from .forms import AdvertisementForm
from django.contrib.auth import logout
from .models import *
from django.utils.text import slugify




def index_main(request):
    list_of_my_etnumerative = []
    enumerative = Enumerative.objects.all()
    my_etnumerative = Enumerative.objects.filter(name=request.user.username)
    posts = Advertisement.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    for i in my_etnumerative:
        for ie in i.enumerative:
            list_of_my_etnumerative.append(ie)
    print(list_of_my_etnumerative)
    return render(request, "app_client/main_clinet_page.html", {
        "posts":posts,
        "my_posts":my_posts,
        "enumerative":enumerative,
        "my_etnumerative":my_etnumerative,
        "list_of_my_etnumerative":list_of_my_etnumerative
        })


def logoute(request):
    return redirect("sure_logoute", answer="no")


def sure_logoute(request, answer):
    posts = Advertisement.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    if answer == "yes":
        logout(request)
        return redirect("index")
    return render(request, "app_client/sure_logout.html", {"posts":posts,"my_posts":my_posts})


def delete_post(request):
    posts = Advertisement.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    to_delete = request.POST.get("to_delete")
    print(to_delete)
    SureTo.objects.create(sure_delete_post=int(to_delete))
    return render(request, "app_client/sure_delete.html", {"posts":posts,"my_posts":my_posts})

def sure_delete_post(request, answer):
    the_delete_post = ""
    
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    sure_to = SureTo.objects.all()
    posts = Advertisement.objects.all()
    
    for i in sure_to:
        the_delete_post = Advertisement.objects.filter(id=i.sure_delete_post)
        if answer == "yes":
            Advertisement.objects.filter(id=i.sure_delete_post).delete()
            SureTo.objects.filter(sure_delete_post=int(i.sure_delete_post)).delete()
            return redirect("main_clinet_page")
        else:
            SureTo.objects.filter(sure_delete_post=i.sure_delete_post).delete()
            return redirect("main_clinet_page")
    return render(request, "app_client/main_clinet_page.html", {"posts":posts,"the_delete_post":the_delete_post,"my_posts":my_posts})




def create_post(request):
    edit = 0
    posts = Advertisement.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    advertisementform = AdvertisementForm(request.POST)
    if request.method == "POST":
        advertisementform = AdvertisementForm(request.POST)
        if advertisementform.is_valid():
            name = advertisementform.cleaned_data["name"]
            slug = advertisementform.cleaned_data["slug"]
            description = advertisementform.cleaned_data["description"]
            category = advertisementform.cleaned_data["category"]
            price = advertisementform.cleaned_data["price"]
            city = advertisementform.cleaned_data["city"]
            image = advertisementform.cleaned_data["image"]
            contac_information = advertisementform.cleaned_data["contac_information"]
            status = advertisementform.cleaned_data["status"]
            
            for i in Advertisement.objects.all():
                if name.lower() in i.name.lower():
                    print("there is post with same name change name please")
                    return render(request, "app_client/create_page.html", {"advertisementform":advertisementform})
            Advertisement.objects.create(
                name=name,
                slug=slug,
                description=description,
                category=category,
                athour=request.user.username,
                price=price,
                city=city,
                image=image,
                contac_information=contac_information,
                status=status,
            )

                
            


    return render(request, "app_client/create_page.html", {"advertisementform":advertisementform, "my_posts":my_posts, "edit": edit})

def edit_post(request, ide):
    edit = 1
    posts = Advertisement.objects.all()
    my_posts = Advertisement.objects.filter(athour=request.user.username)
    advertisementform = AdvertisementForm(request.POST)
    the_game_to_edit = Advertisement.objects.filter(id=ide).first()
    if request.method == "POST":
        advertisementform = AdvertisementForm(request.POST)
        if advertisementform.is_valid() and the_game_to_edit:
            print(the_game_to_edit.status)
            the_game_to_edit.name = advertisementform.cleaned_data["name"]
            the_game_to_edit.slug = advertisementform.cleaned_data["slug"]
            the_game_to_edit.description = advertisementform.cleaned_data["description"]
            the_game_to_edit.category = advertisementform.cleaned_data["category"]
            the_game_to_edit.price = advertisementform.cleaned_data["price"]
            the_game_to_edit.city = advertisementform.cleaned_data["city"]
            the_game_to_edit.image = advertisementform.cleaned_data["image"]
            the_game_to_edit.contac_information = advertisementform.cleaned_data["contac_information"]
            the_game_to_edit.status = advertisementform.cleaned_data["status"]
            the_game_to_edit.save()
            return render(request, "app_client/create_page.html", {"advertisementform":advertisementform, "my_posts":my_posts, "edit":edit, "the_game_to_edit":the_game_to_edit})
        else:
            print("initial")
            advertisementform = AdvertisementForm(initial={
                    "name": the_game_to_edit.name,
                    "description": the_game_to_edit.description,
                    "price": the_game_to_edit.price,
                    "category": the_game_to_edit.category,
                    "city": the_game_to_edit.city,
                    "image": the_game_to_edit.image,
                    "contac_information": the_game_to_edit.contac_information,
                    "status": the_game_to_edit.status,
                })
                
            


    return render(request, "app_client/create_page.html", {"advertisementform":advertisementform, "my_posts":my_posts, "edit":edit, "the_game_to_edit":the_game_to_edit})

