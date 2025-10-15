from .models import *
from rest_framework import serializers
from Userauthentication.models import*


class TaskSerializer(serializers.ModelSerializer):

    owner_name = serializers.SerializerMethodField()
   
    def get_owner_name(self,obj):
        try:
            return obj.owner.first_name
        except Exception as e:
            return None
        
    
    class Meta:
        model = Task
        fields = '__all__'



class UserDropdownSerializer(serializers.ModelSerializer):
    role_id = serializers.SerializerMethodField()
    role_name = serializers.SerializerMethodField()
    
    def get_role_name(self,obj):
        user_roles = UserRole.objects.filter(user=obj).first()
        return user_roles.role.name
    
    def get_role_id(self,obj):
        user_roles = UserRole.objects.filter(user=obj).first()
        return user_roles.role.id
    
    class Meta:
        model = CustomUser
        fields = ('id','first_name','role_id', 'role_name')



class TaskCountSerializer(serializers.Serializer):

    pending_task = serializers.IntegerField()
    inprogress_task = serializers.IntegerField()
    completed_task = serializers.IntegerField()
    due_today_task = serializers.IntegerField()
    due_this_week_task = serializers.IntegerField()
