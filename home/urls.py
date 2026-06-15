from django.urls import path
from . import views
urlpatterns=[
    path('',views.home, name="home"),
    path('about',views.about, name="about"),
    path('contact',views.contact,name="contact"),
    path('url/<str:name>/<str:age>/', views.url_,),
    path('product/<int:id>/',views.get_product_by_id, name='product-detail'),
    path('create/',views.create_product, name='product-create'),
    path('update/<int:id>/',views.update_product, name='product-update'),
    path('delete/<int:id>/',views.delete_product, name='product-delete')
]
