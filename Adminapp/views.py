from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from Adminapp.models import *
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from webapp.models import ContactDb


# Create your views here.
def dashboard(request):
    return render(request, "dashboard.html")

def login_page(request):
    return render(request, "login.html")

def admin_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pswd = request.POST.get("password")
        if User.objects.filter(username__contains=uname).exists():
            x = authenticate(username=uname, password=pswd)
            if x is not None:
                login(request, x)
                request.session["username"] = uname
                request.session["password"] = pswd
                print("Login successful")
                return redirect(dashboard)
            else:
                print("please enter correct password and username")
                return redirect(login_page)
        else:
            print("user not found")
            return redirect(login_page)

def admin_logout(request):
    del request.session["username"]
    del request.session["password"]
    return redirect(login_page)

def add_categories(request):
    return render(request, "add_category.html")

def save_category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        img = request.FILES['image']
        obj = CategoryDb(name=name, description=description, upload_image=img)
        obj.save()
        return redirect(add_categories)

def view_detail(request):
    data = CategoryDb.objects.all()
    return render(request, "view_details.html",{"data":data})

def delete_category(request, c_id):
    data = CategoryDb.objects.filter(id=c_id)
    data.delete()
    return redirect(view_detail)

def edit_category(request, c_id):
    data = CategoryDb.objects.get(id=c_id)
    return render(request, "edit_category.html", {'data': data})

def update_category(request, c_id):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        try:
            img = request.FILES['image']
            obj = FileSystemStorage()
            file = obj.save(img.name, img)
        except MultiValueDictKeyError:
            file = CategoryDb.objects.get(id=c_id).upload_image
        CategoryDb.objects.filter(id=c_id).update(name=name, description=description, upload_image=file)
        return redirect(view_detail)

def add_products(request):
    categories = CategoryDb.objects.all()
    return render(request, "add_product.html", {"categories":categories})

def save_products(request):
    if request.method == "POST":
        categoryname = request.POST.get("cname")
        productname = request.POST.get("pname")
        price = request.POST.get("price")
        description = request.POST.get("description")
        img = request.FILES['image']
        obj = ProductDb(categoryname=categoryname, productname=productname,description=description,price=price, upload_image=img)
        obj.save()
        return redirect(add_products)
def view_products(request):
    data = ProductDb.objects.all()
    return render(request, "view_details_product.html",{"data":data})

def delete_product(request, p_id):
    data = ProductDb.objects.filter(id=p_id)
    data.delete()
    return redirect(view_products)

def edit_product(request, p_id):
    data = ProductDb.objects.get(id=p_id)
    categories = CategoryDb.objects.all()
    return render(request, "edit_products.html",{"data":data,"categories":categories})

def update_product(request, p_id):
    if request.method == "POST":
        categoryname = request.POST.get("cname")
        productname = request.POST.get("pname")
        price = request.POST.get("price")
        description = request.POST.get("description")
        try:
            img = request.FILES['image']
            obj = FileSystemStorage()
            file = obj.save(img.name, img)
        except MultiValueDictKeyError:
            file = ProductDb.objects.get(id=p_id).upload_image
        ProductDb.objects.filter(id=p_id).update(categoryname=categoryname, productname=productname,description=description,price=price, upload_image=file)
        return redirect(view_products)

def contact_details(request):
    data = ContactDb.objects.all()
    return render(request,"contact_details.html",{"data":data})

def delete_contact(request, c_id):
    data = ContactDb.objects.filter(id=c_id)
    data.delete()
    return redirect(contact_details)