from .models import *
from rest_framework import serializers

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        models = Student
        filds = '__all__'