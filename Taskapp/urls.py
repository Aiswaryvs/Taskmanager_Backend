from django.contrib import admin
from django.urls import path,include
from .views import *


urlpatterns = [
path('tasks/',TaskView.as_view()),
path('taskdetails/<int:id>/',TaskUpdateDelete.as_view()),
path('userlist/',UserListView.as_view()),
path('taskcount/',TaskountView.as_view()),

]