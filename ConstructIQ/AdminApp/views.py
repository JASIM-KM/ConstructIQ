from django.shortcuts import render, redirect, get_object_or_404
from .models import Admin
from MyApp.models import Register,Engineer
from AdminApp.models import HouseCategory, ProductCategory, Products, HouseFeature


def admin_login_page(request):

    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')

        try:
            admin = Admin.objects.get(name=name, password=password)

            return render(request, 'index.html', {
                'name': admin.name,
                'email': admin.email
            })

        except Admin.DoesNotExist:
            return render(request, 'AdminLogin.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'AdminLogin.html')


def users_page(request):
    users = Register.objects.all().order_by('id')
    return render(request,"users.html",{"users":users})

def pending_engineers(request):
    engineers = Engineer.objects.filter(status="pending")
    return render(request,'engineers.html',{'engineers':engineers,'title':'Pending Engineers'})

def approved_engineers(request):
    engineers = Engineer.objects.filter(status="approved")
    return render(request,'engineers.html',{'engineers':engineers,'title':'Approved Engineers'})

def rejected_engineers(request):
    engineers = Engineer.objects.filter(status="rejected")
    return render(request,'engineers.html',{'engineers':engineers,'title':'Rejected Engineers'})



def approve_engineer(request, id):
    eng = Engineer.objects.get(id=id)
    eng.status = 'approved'
    eng.save()
    return redirect('pending_engineers')


def reject_engineer(request, id):
    eng = Engineer.objects.get(id=id)
    eng.status = 'rejected'
    eng.save()
    return redirect('pending_engineers')

def delete_user(request, user_id):
    if request.method == "POST":
        user = get_object_or_404(Register, id=user_id)
        user.delete()
    return redirect('users_page')

def delete_engineer(request, id):
    engineer = Engineer.objects.get(id=id)
    engineer.delete()
    return redirect("approved_engineers")   # or engineer list page





def productcategory_list(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if name:
            ProductCategory.objects.create(name=name)
        return redirect("productcategory_list")

    data = ProductCategory.objects.all()
    return render(request, "productcategory_list.html", {"data": data})


def productcategory_delete(request, id):
    ProductCategory.objects.filter(id=id).delete()
    return redirect("productcategory_list")

def product_list(request):
    products = Products.objects.select_related('category').all()
    return render(request,"product_list.html",{"products":products})




def product_add(request):
    categories = ProductCategory.objects.all()

    if request.method == "POST":
        cat_id = request.POST.get("category")

        print("CATEGORY ID:", cat_id)  # DEBUG

        if not cat_id:
            return render(request, "product_add.html", {
                "categories": categories,
                "error": "Please select a category"
            })

        category = get_object_or_404(ProductCategory, id=cat_id)

        product = Products(
            category=category,
            name=request.POST.get("name"),
            image=request.FILES.get("image"),
            price=request.POST.get("price"),
            quantity=request.POST.get("quantity"),
            description=request.POST.get("description"),
        )
        product.save()

        print("PRODUCT SAVED ✅")

        return redirect("product_list")

    return render(request, "product_add.html", {"categories": categories})





def product_edit(request, id):
    product = get_object_or_404(Products, id=id)
    categories = ProductCategory.objects.all()

    if request.method == "POST":
        product.category_id = request.POST.get("category")
        product.name = request.POST.get("name")
        product.price = request.POST.get("price")
        product.quantity = request.POST.get("quantity")
        product.description = request.POST.get("description")

        if request.FILES.get("image"):
            product.image = request.FILES.get("image")

        product.save()
        return redirect("product_list")

    return render(request, "product_edit.html", {
        "product": product,
        "categories": categories
    })

def product_delete(request, id):
    Products.objects.filter(id=id).delete()
    return redirect("product_list")


def housefeature_list(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if name:
            HouseFeature.objects.create(name=name)
        return redirect("housefeature_list")

    data = HouseFeature.objects.all()
    return render(request, "housefeature_list.html", {"data": data})


def housefeature_delete(request, id):
    HouseFeature.objects.filter(id=id).delete()
    return redirect("housefeature_list")



def house_category_list(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if name:
            HouseCategory.objects.create(name=name)
        return redirect("house_category_list")

    categories = HouseCategory.objects.all()
    return render(request, "house_category_list.html", {"categories": categories})


def house_category_edit(request, id):
    category = get_object_or_404(HouseCategory, id=id)

    if request.method == "POST":
        category.name = request.POST.get("name")
        category.save()
        return redirect("house_category_list")

    return render(request, "house_category_edit.html", {"category": category})


def house_category_delete(request, id):
    category = get_object_or_404(HouseCategory, id=id)
    category.delete()
    return redirect("house_category_list")