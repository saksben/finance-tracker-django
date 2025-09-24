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
from .views import UserViewSet, CategoryViewSet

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

category_list = CategoryViewSet.as_view({
    "get": "list",
    "post": "create",
})

urlpatterns = [
    # Users
    path("api/users", user_list, name="user-list-create"),
    path("api/users/<int:pk>", user_detail, name="user-detail"),

    # Categories
    path("api/categories", category_list, name="category-list-create"),
]