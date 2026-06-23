from django.shortcuts import render, redirect
from Adminapp.models import CategoryDb, ProductDb
from webapp.models import *


# Create your views here.
def index(request):
    categories = CategoryDb.objects.all()
    products = ProductDb.objects.all()[:8]
    product = ProductDb.objects.filter(categoryname="Fresh Vegetables")
    return render(request, "index.html", {"categories": categories, "products": products, "product": product})


def about(request):
    return render(request, "about.html")


def product(request):
    products = ProductDb.objects.all()
    cat = CategoryDb.objects.all()[:5]
    features = ProductDb.objects.all()[:7]
    context = {"products": products,
               "cat": cat,
               "features": features}
    return render(request, "product.html", context)


def fil_product(request, cat_name):
    products = ProductDb.objects.filter(categoryname=cat_name)
    cat = CategoryDb.objects.all()[:5]
    features = ProductDb.objects.all()[:7]
    context = {"products": products,
               "cat": cat,
               "features": features}
    return render(request, "filtered_product.html", context)


def contact(request):
    return render(request, "contact.html")


def save_contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        subject = request.POST.get("subject")
        email = request.POST.get("email")
        message = request.POST.get("msg")
        obj = ContactDb(name=name, subject=subject, email=email, message=message)
        obj.save()
        return redirect(contact)


def single_product(request, pro_id):
    product = ProductDb.objects.get(id=pro_id)
    cat = CategoryDb.objects.all()[:5]
    features = ProductDb.objects.all()[:6]
    related = ProductDb.objects.all()[:8]
    context = {"product": product,
               "cat": cat,
               "features": features,
               "related": related}
    return render(request, "single_item.html", context)


def cart(request):
    return render(request, "cart.html")


def checkout(request):
    return render(request, "checkout.html")


def user_register(request):
    return render(request, "registration.html")


def save_register(request):
    if request.method == "POST":
        uname = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm")
        obj = RegisterDb(name=uname, password=password, email=email, confirm_password=confirm)
        if RegisterDb.objects.filter(name=uname).exists():
            print("Username already exists..!")
            return redirect(user_register)
        elif RegisterDb.objects.filter(email=email).exists():
            print("Email already exists..!")
            return redirect(user_register)
        else:
            obj.save()
            return redirect(user_register)

def user_login(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        pswd = request.POST.get('password')
        if RegisterDb.objects.filter(name=uname, password=pswd).exists():
            request.session['name'] = uname
            request.session['password'] = pswd
            return redirect(index)
        else:
            print("Username doesn't exist...!")
            return redirect (user_register)
    else:
        print("Invalid Login...!")
        return redirect(user_register)

def user_logout(request):
    del request.session["name"]
    del request.session["password"]
    return redirect(user_register)

def privacy(request):
    return render(request,"privacy_policy.html")

def terms(request):
    return render(request,"terms.html")

def return_policy(request):
    return render(request,"return_policy.html")

def fact(request):
    return render(request,"FAQ.html")