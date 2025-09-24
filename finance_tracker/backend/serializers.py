from rest_framework import serializers
from .models import User, Category


class CreateUserSerializer(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = User
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class UpdateUserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(required=False)

    class Meta:
        model = User
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class UserSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()

    class Meta:
        model = User
        fields = ["id", "name"]


class CreateCategorySerializer(serializers.ModelSerializer):
    name = serializers.CharField()

    class Meta:
        model = Category
        fields = ["id", "name"]
        extra_kwargs = {"id": {"read_only": True}}


class CategorySerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()

    class Meta:
        model = Category
        fields = ["id", "name"]