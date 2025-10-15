from django.urls import path
from . import views

app_name = "csdn_auth"


urlpatterns = [
    path('login/', views.csdn_login, name='login'),
    path('logout/', views.csdn_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('captcha/',views.send_email_captcha,name='send_email_captcha'),

]