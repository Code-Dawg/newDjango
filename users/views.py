import django
from django.http import HttpResponse
from django.shortcuts import render

from home import form
from users.tasks import send_email_task
from .forms import UserCreationForm,UserLoginForm
from django.shortcuts import redirect
from django.contrib.auth import authenticate,login,logout
from django.conf import settings
from django.core.mail import send_mail


#for email sending
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from .models import CustomUser
from django.urls import  reverse
from .tasks import send_email_task




def login_view(request):
    form=UserLoginForm()
    if request.method=="POST":
        form =UserLoginForm(request.POST)
        if form.is_valid(): 
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password')
            user=authenticate(request,username=username,password=password)
            if user is not None:
                login(request,user)
                return redirect('home')
    return render(request,'user/login.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('home')


# def send_email(request):
#     send_email_task.delay()
#     return HttpResponse("Email is being sent in the background!")


#for email verification
class TokenGenerator(PasswordResetTokenGenerator):
    pass
account_activation_token=TokenGenerator()
def register(request):
    form=UserCreationForm()
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.is_active=False
            user.save()
            #encodeing user id and token generation
            uidb64=urlsafe_base64_encode(force_bytes(user.pk))
             #token generation
            token=account_activation_token.make_token(user)
            #current site domain
            domain=get_current_site(request).domain
            activation_link = f"http://{domain}{reverse('activate', kwargs={'uidb64': uidb64, 'token': token})}"

            send_email_task.delay(
                user.email,
                user.username,
                activation_link
            )

            return HttpResponse("Please check your email to activate your account.")
    return render(request,'user/register.html',{'form':form})
def activate(request,uidb64,token):
    try:
        uid=force_str(urlsafe_base64_decode(uidb64))
        user=CustomUser.objects.get(pk=uid)
    except(TypeError,ValueError,OverflowError,CustomUser.DoesNotExist):
        user=None
    if user is not None and account_activation_token.check_token(user,token):
        user.is_active=True
        user.save()
        login(request,user)
        return redirect('home')
    else:
        return HttpResponse("Activation link is invalid!")
    

    

       