from rest_framework import serializers
from .models import Register, Engineer,  EngineerWork, WorkImages

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Register
        fields = '__all__'

class EngineerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Engineer
        fields = '__all__'
class WorkImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkImages
        fields = ["id", "image"]


class EngineerWorkSerializer(serializers.ModelSerializer):

    images = WorkImageSerializer(many=True, read_only=True)

    class Meta:
        model = EngineerWork
        fields = "__all__"