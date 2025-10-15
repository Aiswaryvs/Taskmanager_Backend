from django.shortcuts import render
from oauth2_provider.contrib.rest_framework import TokenHasReadWriteScope, TokenHasScope
from rest_framework import generics, permissions
from rest_framework.views import APIView
from .services import *


# Create your views here.
class TaskView(APIView):

    permission_classes = [permissions.IsAuthenticated, TokenHasReadWriteScope]

    def get(self,request):
        return get_all_tasks(request=request)
        
    
    def post(self,request):
        return add_tasks(request=request)
        


class TaskUpdateDelete(APIView):

    permission_classes = [permissions.IsAuthenticated, TokenHasReadWriteScope]

    def get(self,request,id):
        return get_task_deatails(request=request,id=id)
         

    def put(self,request,id):
        return update_task(request=request,id=id)
        
    
    def delete(self,request,id):
        return delete_task(request=request,id=id)


class UserListView(APIView):
      
    permission_classes = [permissions.IsAuthenticated, TokenHasReadWriteScope]

    def get(self,request):
        return fetch_user_list(request=request)
    
class TaskountView(APIView):
      
    permission_classes = [permissions.IsAuthenticated, TokenHasReadWriteScope]

    def get(self,request):
        return task_count(request=request)