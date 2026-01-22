"""
Main URL Configuration for task_management project
File: task_management/urls.py
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks import views

router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='task')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/register/', views.register, name='register'),
    path('api/auth/login/', views.login, name='login'),
    path('api/', include(router.urls)),
]

"""
App URL Configuration
File: tasks/urls.py (if you prefer separate app urls)
"""
# from django.urls import path
# from . import views
# 
# urlpatterns = [
#     path('register/', views.register, name='register'),
#     path('login/', views.login, name='login'),
# ]