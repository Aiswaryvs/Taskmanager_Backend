from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager
from  Taskapp.models import *
# Create your models here.

class CustomUserManager(BaseUserManager):

    use_in_migrations = True

    def create_user(self, email, password, **extra_fields):
    
        if not email:
            raise ValueError(_('The Email must be set'))
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        
            extra_fields.setdefault('is_staff', True)
            extra_fields.setdefault('is_superuser', True)
            extra_fields.setdefault('is_active', True)
            if extra_fields.get('is_staff') is not True:
                raise ValueError(_('Superuser must have is_staff=True.'))
            if extra_fields.get('is_superuser') is not True:
                raise ValueError(_('Superuser must have is_superuser=True.'))
            return self.create_user(email, password, **extra_fields)

   
class CustomUser(AbstractUser):
    username=None
    id = models.AutoField(primary_key=True)
    email = models.EmailField(max_length=255, unique=True)    
    address = models.TextField(null=True,blank=True)
    phonenumber = models.CharField(max_length=15,unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, null=True, blank=True)
    last_login = models.DateTimeField(auto_now=False, auto_now_add=True)
    is_superuser = models.BooleanField(default=False)
    is_created = models.DateTimeField(auto_now=False, auto_now_add=True)
    is_updated = models.DateTimeField(auto_now=True, auto_now_add=False)
    is_active =  models.BooleanField(default=True)
    is_verified =  models.BooleanField(default=False)
    objects=CustomUserManager()
    USERNAME_FIELD ='email'
    REQUIRED_FIELDS = []
       
    
class Role(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    is_created = models.DateTimeField(auto_now=False, auto_now_add=True)
    is_updated = models.DateTimeField(auto_now=True, auto_now_add=False)
    is_active =  models.BooleanField(default=True)


class UserRole(models.Model):
    id = models.AutoField(primary_key=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    is_created = models.DateTimeField(auto_now=False, auto_now_add=True)
    is_updated = models.DateTimeField(auto_now=True, auto_now_add=False)
    is_active =  models.BooleanField(default=True)    
