from rest_framework import viewsets, mixins
from .models import User, Category, Budget, Transaction
from .serializers import (
    UserSerializer, 
    CreateUserSerializer, 
    UpdateUserSerializer,
    CategorySerializer,
    CreateCategorySerializer,
    BudgetSerializer,
    CreateBudgetSerializer,
    UpdateBudgetSerializer,
    TransactionSerializer,
    CreateTransactionSerializer,
    UpdateTransactionSerializer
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


class BudgetViewSet(viewsets.ModelViewSet):
    queryset = Budget.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateBudgetSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateBudgetSerializer
        return BudgetSerializer


class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return CreateTransactionSerializer
        elif self.action in ["update", "partial_update"]:
            return UpdateTransactionSerializer
        return TransactionSerializer