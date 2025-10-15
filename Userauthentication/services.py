from .models import *
from django.db.models import Q
from rest_framework.response import Response
from rest_framework import status
from .serializers import *
from constants.responses import *
import requests
from taskManagement import settings


def user_registration(request):
    
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid(raise_exception=True):       
        serializer.save()
        return success_response(status=status.HTTP_201_CREATED,message="User Created Successfully",data=serializer.data)
    

def oauth_login(username, password):
    url = settings.API_URL + 'o/token/'
    print(url)
    client_id = settings.client_id
    client_secret = settings.client_secret
    data = [
        ('grant_type', 'password'),
        ('username', username),
        ('password', password),
    ]
    response = requests.post(url, data=data, auth=(client_id, client_secret), verify=False)
    data = {
        'grant_type': 'password',
        'username': username,
        'password': password,
        'client_id': client_id,
        'client_secret': client_secret,
    }
    response = requests.post(url, data=data)
    data = response.json()
    data["status"]=response.status_code
    return data


def login(request):
   
    serializer = LoginSerializers(data=request.data)
    if serializer.is_valid(raise_exception=True):
        uname = serializer.validated_data["username"]
        username = uname.lower()
        password = serializer.validated_data["password"]
        try:
            user = CustomUser.objects.get(Q(email__iexact=username) | Q(phonenumber__iexact=username), is_active=True)
        except CustomUser.DoesNotExist:
            return failure_response(status=status.HTTP_401_UNAUTHORIZED, message="User not Registered", data='')
        username = user.email
        results = oauth_login(username, password)
        if results["status"] == 200:
            results["id"] = user.id
            results["name"] = user.first_name
            user_roles = UserRole.objects.filter(user=user, is_active=True)
            roles_data = []
            for user_role in user_roles:
                role_info = {
                    "role_name": user_role.role.name,
                    "role_id": user_role.role.id,
                    "email":user_role.user.email,
                    "phonenumber":user_role.user.phonenumber,
                   

                }
                roles_data.append(role_info)
            results["roles"] = roles_data
            return success_response(status=status.HTTP_200_OK, message="Login Success", data=results)
        else:
            if 'status' in results:
                del results['status']
            return failure_response(status=status.HTTP_401_UNAUTHORIZED, message="Login Failed", data=results)