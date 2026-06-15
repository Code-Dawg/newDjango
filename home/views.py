from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from . models import Product
from .form import ProductCreateForm ,ProductUpdateForm
from django.contrib.auth.decorators import login_required

# Create your views here.
def about(request):
    return render(request,'home/about.html')
  
def contact(request):
    
    return render(request,'home/contact.html')

def url_(request,name,age):
    return HttpResponse(f"Hello {name},your age is{age}")

def home(request):
    products=Product.objects.all() 
    context={
        'products':products   
    }
    return render(request,"home/base.html",context)
@login_required
def get_product_by_id(request,id):
    product=get_object_or_404(Product, id=id)
    context={
        'product':product
    }
    return render(request,'home/product.html',context)

# def update_product(request):
#     if request.method=='Post':
#         name=request.POST('name')
#         price=request.POST('price')
#         product=Product(name=name,price=price)
#         product.save()
#     return render(request,'create.html')

@login_required
def create_product(request):
    form=ProductCreateForm()
    if request.method=='POST':
        form=ProductCreateForm(request.POST,request.FILES)
        if form.is_valid():
            product=form.save(commit=False)
            product.owner=request.user
            product.save()
            return redirect('product-detail')
   
    return render(request,'home/create.html', {'form': form})
@login_required
def update_product(request,id):

    product = get_object_or_404(Product, id=id)
    if product.owner != request.user:
        return HttpResponse("You are not the owner",status=403)
    form=ProductUpdateForm(instance=product)
    if request.method=='POST':
        form=ProductUpdateForm(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return redirect('product-detail', id=product.id)
    return render(request,'home/update.html',{'form':form})

@login_required
def delete_product(request,id):
    product=get_object_or_404(Product, id=id)
    if product.owner != request.user:
        return HttpResponse("You are not the owner",status=403)
    product.delete()
    return redirect('home')
