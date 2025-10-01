# accounts/urls.py
from django.urls import path
from .views import login_view
from .views import register_view

urlpatterns = [
    path('login/', login_view),
    path('register/', register_view),
]
