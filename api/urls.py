
from django.urls import path, re_path
from api import views

urlpatterns = [
    path('register', views.RegisterAPI.as_view()),
    path('login', views.LoginAPI.as_view()),
    re_path('test_token', views.test_token)
]
