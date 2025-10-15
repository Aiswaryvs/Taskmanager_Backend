from .models import *
from django.db.models import Q
from Userauthentication.models import *
from django.db import transaction
from constants.responses import *
from taskManagement import settings
from .serializers import *
import datetime
import pytz

def add_tasks(request):

    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid(raise_exception = True):
        task_name = serializer.validated_data['title']
        task_name = task_name.title()
        serializer.validated_data['title'] = task_name
        if Task.objects.filter(title__iexact=task_name,is_active=True).exists():
            return failure_response(status=status.HTTP_400_BAD_REQUEST,message="Duplicate Task Exsist",data='')
        else:
            with transaction.atomic():
                task = serializer.save()
                task.is_active = True
                task.save()
                return success_response(status=status.HTTP_201_CREATED,message="Task Created Successfully",data=serializer.data)

def get_all_tasks(request):
    
    search_field = request.GET.get('search_field', None)
    search_value = request.GET.get('search_value', None)
    task_status= request.GET.get('task_status',None)
    task_priority= request.GET.get('priority',None)
    duedate = request.GET.get('duedate',None)
    current_user  = request.user
    role = UserRole.objects.get(user=current_user,is_active=True).role
    if role.id in[2]:
        queryset = Task.objects.filter(is_active=True,owner=current_user)
    else:
        queryset = Task.objects.filter(is_active=True)
    space_tz = pytz.timezone(settings.SPACE_TIMEZONE)
    
    if search_field and search_value:
        if search_field == 'status':
            queryset = queryset.filter(status__icontains=search_value)
        elif search_field == 'priority':
            queryset = queryset.filter(priority__icontains=search_value)
        elif search_field == 'due_date':
            queryset = queryset.filter(due_date__date=search_value)
    
    if task_status:
        queryset = queryset.filter(status=task_status)
    if task_priority:
        queryset = queryset.filter(priority=task_priority)
    if duedate:
        due_obj = datetime.datetime.strptime(duedate, '%Y-%m-%d')
        queryset=queryset.filter(due_date__date=due_obj)
    
    serializer = TaskSerializer(queryset,many=True)    
    return success_response(status=status.HTTP_200_OK,message='Tasks Fetched Successfully',data=serializer.data)

def get_task_deatails(request,id):
    task = Task.objects.get(id=id,is_active=True)
    serializer = TaskSerializer(task)    
    return success_response(status=status.HTTP_200_OK,message='',data=serializer.data)

def update_task(request,id):
    task_obj = Task.objects.get(id=id,is_active=True)
    serializer = TaskSerializer(data=request.data, instance=task_obj,partial=True)
    if serializer.is_valid(raise_exception = True):
        task_name = serializer.validated_data['title']
        task_name = task_name.title()
        serializer.validated_data['title'] = task_name
        if Task.objects.filter(title__iexact=task_name,is_active=True).exclude(id=id).exists():
            return failure_response(status=status.HTTP_400_BAD_REQUEST,message="Duplicate Task Exsist",data='')
        else:
            with transaction.atomic():
                serializer.save()
                return success_response(status = status.HTTP_200_OK,message="Task Updated Successfully",data = '')

def delete_task(request,id):
    task = Task.objects.get(id=id,is_active=True)
    with transaction.atomic():
        task.is_active = False
        task.save()
        return success_response(status = status.HTTP_200_OK,message = "Task Deleted Successfully",data = '')


def fetch_user_list(request):
    user_roles = UserRole.objects.filter(is_active=True).exclude(role__id__in=[1]).values_list('id',flat=True)
    users = CustomUser.objects.filter(id__in=user_roles,is_active=True)
    serializer = UserDropdownSerializer(users, many=True)
    return success_response(status=status.HTTP_200_OK,message="Data Fetched Successfully",data=serializer.data)


def task_count(request):

    role_obj = UserRole.objects.get(user=request.user, is_active=True)
    if role_obj.role_id ==1:
        task_obj = Task.objects.filter(is_active=True)
    else :
        task_obj = Task.objects.filter(is_active=True,owner=request.user)
    current_date = datetime.datetime.now().date()
   
    pending_task = task_obj.filter(status=1).count()
    inprogress_task = task_obj.filter(status=2).count()
    completed_task = task_obj.filter(status=3).count()
    due_today_task = task_obj.filter(due_date__date=current_date).count()
    due_this_week_task= task_obj.filter(due_date__week=current_date.isocalendar()[1]).count()
    result = {
        "pending_task":pending_task,
        "inprogress_task": inprogress_task,
        "completed_task":completed_task,
        "due_today_task": due_today_task,
        "due_this_week_task":due_this_week_task
    }

    serializer = TaskCountSerializer(data=result)
    serializer.is_valid(raise_exception=True)
    return success_response(status=status.HTTP_200_OK, data=serializer.validated_data, message="Details Fetched Successfully")