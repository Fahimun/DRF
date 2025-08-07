from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

@api_view(['GET'])
def hello(request):
    data = {
        "name": "Tasir",
        "age": 2
    }
    return Response(data, status=status.HTTP_200_OK)
