from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from django.template import loader
from .models import Category,Products,Cart
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login,logout
import requests
# Create your views here.

def Link1(request):
    return HttpResponse('welcome to course django')
def get_remote_products(request):
    url="https://fakestoreapi.com/products"
    respnse=requests.get(url)
    data=respnse.json()
    return JsonResponse(data,safe=False)


def get_remote_productsviews(request):
     url="https://fakestoreapi.com/products"
     respnse=requests.get(url)
     data=respnse.json()
     return render(request,'getremote_products.html',{"data":data})
def Landpage(request):
    category=Category.objects.all()
    context={
        'data':category
    }
    return render(request,'Landpage.html',context)#قراءة البيانات من الجدول
    
def aboutus(request):
    template=loader.get_template('aboutus.html')
    return HttpResponse(template.render())
def inviose(request):
    if request.method=="POST":
        phone_id=request.POST.get("phone_id")
        first_name=request.POST.get("first_name")
        last_name=request.POST.get("last_name")
        phone_number=request.POST.get("phone_number")
        email=request.POST.get("email")

    phone=[
        {
            "id":"001",
           "name":"iphone 15 pro",
           "brand":"Apple",
           "price":"5553",
           "color":"Gray",
           "storge":"250GB",
           "image":"images/iphone15.jpg"

        },
          {
            "id":"002",
           "name":"pixel 8 pro",
           "brand":"Google",
           "price":"3300",
           "color":"Black",
           "storge":"64GB",
           "image":"images/pixel8.jpg"

        },
          {
            "id":"003",
           "name":"Galaxy s24 ultra",
           "brand":"Samsung",
           "price":"2004",
           "color":"Black",
           "storge":"250GB",
           "image":"images/galaxy_s24.jpg"

        },

    ]
    
    phones=[p for p in phone if str(p["id"])==str(phone_id)]
    return render(request,"invioce.html",{
       "first_name":first_name,
       "last_name":last_name,
       "phone_number":phone_number,
       "email":email,
       "product":phone
    })
    


def blog(request):
    template=loader.get_template('blog.html')
    return HttpResponse(template.render())
def getphonemenue(request):
    id=request.GET.get("id")
    Product=Products.objects.filter(category_id=id)
    Maindata={
        "product":Product
    }
    return render(request,"phonemenue.html",Maindata)
     

def GetData(request):
    data={
        'name':'ahmed',
        'age':20,
        'skils':['python','javascript','html'],
        'name':'rana',
        'age':25,
        'skils':['python','javascript','html'],
        'name':'lamia',
        'age':22,
        'skils':['python','javascript','html']
    }
    return JsonResponse(data)
def data(request,name):
    return HttpResponse(name)

def add(request,p1,p2,p3):
    return HttpResponse(p1* " " * p2* " " * p3)
def exam(request, p1,p2,p3):
    return HttpResponse(p1 + " " + p2 + " " + p3)

def runindex(request):
    template=loader.get_template('index.html')
    return HttpResponse(template.render())

def Details(request):
    id=request.GET.get("id")
    Product=Products.objects.filter(id=id)
    Maindata={
         "product":Product
    }
    return render(request,"Details.html",Maindata)

def add_cart(request):
  product_id = request.GET.get("id") 
    
  cart_item, created = Cart.objects.get_or_create(
     product_id=product_id,
     defaults={"quntity": 1}
      )

  if not created:
        cart_item.quntity += 1
        cart_item.save()

    
  Product=Products.objects.filter(id=product_id)
  context={
        "product":Product
    }
  return render(request,"Details.html",context)
@login_required(login_url='auth_login')
def checkout(request):
    Cart_item=Cart.objects.select_related("product").all()
    context={
        'cart':Cart_item
    }
    return render(request,'checkout.html',context)

def auth_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("Checkout")

    return render(request, "auth/auth_login.html")
@csrf_exempt
def auth_register(request):
    if request.method == "POST":  
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('auth_login')  
    else:
       form = UserCreationForm()
    return render(request, 'auth/auth_register.html', {'form': form})

def auth_logout(request):
    logout(request)  
    return redirect('auth_login')  
def cartproduct(request):
    Cart_item=Cart.objects.select_related("product").all()
    
    context={
        'cart':Cart_item
    }
    return render(request,'cartproduct.html',context)