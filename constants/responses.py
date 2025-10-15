import sys
import traceback
from rest_framework.response import Response
from rest_framework import status


def success_response(status, message, data):
    return Response(
        {
             "status": 0, 
             "message": message, 
              "data": data
        },
        status=status
    )

def failure_response(status, message, data):
    return Response(
        {
             "status": 1, 
             "message": message, 
              "data": data
        },
        status=status
    )