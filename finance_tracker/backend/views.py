from rest_framework import viewsets, mixins
from .models import User, Category
from .serializers import (
    UserSerializer, 
    CreateUserSerializer, 
    UpdateUserSerializer,
    CategorySerializer,
    CreateCategorySerializer,
    )


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateUserSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateUserSerializer
        return UserSerializer


class CategoryViewSet(mixins.ListModelMixin,
                      mixins.CreateModelMixin,
                      viewsets.GenericViewSet):
    queryset = Category.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateCategorySerializer
        return CategorySerializer