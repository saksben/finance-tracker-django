"""
URL configuration for finance_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import UserViewSet, CategoryViewSet, BudgetViewSet, TransactionViewSet

# User routes
user_list = UserViewSet.as_view({
    "get": "list",
    "post": "create",
})

user_detail = UserViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})

# Category routes
category_list = CategoryViewSet.as_view({
    "get": "list",
    "post": "create",
})

# Budget routes
budget_list = BudgetViewSet.as_view({
    "get": "list",
    "post": "create",
})
budget_detail = BudgetViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})

# Transaction routes
transaction_list = TransactionViewSet.as_view({
    "get": "list",
    "post": "create",
})
transaction_detail = TransactionViewSet.as_view({
    "get": "retrieve",
    "put": "update",
    "patch": "partial_update",
    "delete": "destroy",
})

urlpatterns = [
    # Users
    path("api/users", user_list, name="user-list-create"),
    path("api/users/<int:pk>", user_detail, name="user-detail"),
    path("api/users/", user_list), # Ending slash because the browser is causing problems
    path("api/users/<int:pk>/", user_detail),

    # Categories
    path("api/categories", category_list, name="category-list-create"),
    path("api/categories/", category_list),

    # Budget
    path("api/budgets", budget_list, name="budget-list-create"),
    path("api/budgets/<int:pk>", budget_detail, name="budget-detail"),
    path("api/budgets/", budget_list),
    path("api/budgets/<int:pk>/", budget_detail),

    # Transaction
    path("api/transactions", transaction_list, name="transaction-list-create"),
    path("api/transactions/<int:pk>", transaction_detail, name="transaction-detail"),
    path("api/transactions/", transaction_list),
    path("api/transactions/<int:pk>/", transaction_detail),
]