from django.shortcuts import render
from Userauthentication.services import *
from rest_framework.views import APIView


# Create your views here.
class UserRegistrationView(APIView):
         
    def post(self,request):
        return user_registration(request=request)
    
class UserLoginView(APIView):
    
    def post(self, request):
        return login(request=request)