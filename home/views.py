from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

# Create your views here.
def about(request):
    return render(request,'about.html')
  
def contact(request):
    
    return render(request,'contact.html')

def url_(request,name,age):
    return HttpResponse(f"Hello {name},your age is{age}")

def home(request):
    products=Product.objects.all() #orm
    context={
        'products':products   
    }
    return render(request,"base.html",context)