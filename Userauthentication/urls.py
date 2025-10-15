from django.contrib import admin
from django.urls import path,include
from Userauthentication.views import *



urlpatterns = [
path('register/',UserRegistrationView.as_view()),
path('login/',UserLoginView.as_view()),

]