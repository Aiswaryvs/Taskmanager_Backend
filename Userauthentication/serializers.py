from rest_framework import serializers
from rest_framework.validators import ValidationError
from .models import *




class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(style={'input_type': 'password'}, write_only=True)
    confirm_password = serializers.CharField(style={'input_type': 'password'}, write_only=True)
    
    class Meta:
        model = CustomUser
        fields = ('id','first_name', 'last_name', 'email', 'phonenumber', 'password','address','confirm_password')

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('confirm_password'):
            raise ValidationError("Those Passwords don't match")
        return attrs
            
    def create(self, validated_data):
        password = validated_data.pop('password')
        confirm_password = validated_data.pop('confirm_password')
        user = self.Meta.model(**validated_data)
        user.set_password(password)
        user.is_verfied = True
        user.full_clean()
        user.save()
        role = Role.objects.get(name='Customer', is_active=True)
        user_role =  UserRole.objects.create(user=user,role=role)
        user_role.full_clean()      
        user_role.save()      
        return user  

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            if attr == 'password':
                instance.set_password(value)
            else:
                setattr(instance, attr, value)
        instance.save()
        return instance


class LoginSerializers(serializers.Serializer):
    username = serializers.CharField(max_length=255)
    password = serializers.CharField(
        style={'input_type': 'password'},
        trim_whitespace=False,
        max_length=128,
        write_only=True
    )
