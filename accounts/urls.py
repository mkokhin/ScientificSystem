# accounts/urls.py
from django.urls import path
from .views import RegisterView, ProfileView, CustomLoginView, logout_view

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),  # Добавил выход
]