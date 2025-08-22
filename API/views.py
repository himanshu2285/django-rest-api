from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializer import User_Serializer

#Creating Endpoints

@api_view(['GET'])
def get_users(request):
    users = User.objects.all()
    serializer = User_Serializer(users, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def create_user(request):
    serialzer = User_Serializer(data = request.data)
    if serialzer.is_valid():
        serialzer.save()
        return Response(serialzer.data, status=status.HTTP_201_CREATED)
    return Response(serialzer.errors, status=status.HTTP_400_BAD_REQUEST)
