from django.urls import path
from . import views
urlpatterns=[
    path('login/',views.login_view,name="login"),
    path('register/',views.register,name="register"),
    path('logout/',views.logout_view,name='logout'),
    # path('sendmail/',views.send_email,name='sendmail'),
    path('activate/<uidb64>/<token>/',views.activate,name='activate'),
]