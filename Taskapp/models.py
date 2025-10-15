from Userauthentication.models import *
from django.db import models


# Create your models here.
class Task(models.Model):

    STATUS_CHOICES  = ((1, 'Pending'), (2, 'In-progress'),(3,'Completed'))
    PRIORITY_CHOICES  = ((1, 'Low'), (2, 'Medium'),(3,'High'))

    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=50)
    description = models.TextField(null=True,blank=True)
    status  = models.IntegerField(choices=STATUS_CHOICES)
    priority  = models.IntegerField(choices=PRIORITY_CHOICES)
    due_date = models.DateTimeField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, auto_now_add=False)
    owner = models.ForeignKey('Userauthentication.CustomUser',on_delete=models.CASCADE,null=True,blank=True,related_name='created_owner')
    is_active =  models.BooleanField(default=True)