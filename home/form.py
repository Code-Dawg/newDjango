from django.forms import ModelForm
from .models import Product


class ProductCreateForm(ModelForm):
    class Meta:
        model=Product
        fields=['name','price','image']
        
class ProductUpdateForm(ModelForm):
    class Meta:
        model=Product
        fields=['name','price','image']


