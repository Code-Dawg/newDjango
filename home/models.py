from django.db import models
# from django.contrib.auth.models import User
from django.conf import settings
USER=settings.AUTH_USER_MODEL

# Create your models here.
class Product(models.Model):
    owner=models.ForeignKey(USER, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    price=models.FloatField()
    usefor=models.CharField(max_length=100, null=True)
    company=models.CharField(max_length=100, null=True)
    image=models.ImageField(upload_to='static/product_images/', null=True, blank=True)
    
    def __str__(self):
        return self.name

