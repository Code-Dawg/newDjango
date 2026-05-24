from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    context={
        'name':'Darshan',
        'age':25,
    }
    return render(request,'base.html',context)
def about(request):
    return render(request,'about.html')
  
def contact(request):
    return render(request,'contact.html')
