from rest_framework import serializers
from .models import User

#This is basically for converting Model Data into JSON format
class User_Serializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'