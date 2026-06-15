


# @shared_task(bind=True)
# def send_email_task(self):
#     subject = 'Hello from Darshan'
#     message = 'This is a test email sent from a Celery task.'
#     email_from = settings.EMAIL_HOST_USER
#     recipient_list = ['darshanpaudel16@gmail.com']
#     fail_silently = False,

#     send_mail(subject, message, email_from, recipient_list, fail_silently=fail_silently)
#     return HttpResponse("Email sent successfully!")
from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from django.http import HttpResponse

from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
@shared_task
def send_email_task(email, username, activation_link):
    
    subject = "Welcome to Our Platform"

    context = {
        "username": username,
        "activation_link": activation_link,
    }

    html_content = render_to_string(
        "user/welcome_email.html",
        context
    )

    text_content = f"Hi {username}, Thank you for registering. please click the following link to activate your account: {activation_link}"

    email_message = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=settings.EMAIL_HOST_USER,
        to=[email],
    )

    email_message.attach_alternative(html_content, "text/html")
    try:
        email_message.send(fail_silently=False)
        return "Email sent successfully"
    except Exception as e:
        # Raise so Celery records the failure in task status/logs
        raise