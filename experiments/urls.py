from django.urls import path
from .views import create_experiment, list_experiments, edit_experiment

urlpatterns = [
    path('create/', create_experiment, name='experiment-create'),
    path('list/', list_experiments, name='experiment-list'),
    path('edit/<int:id>/', edit_experiment, name='experiment-edit'),
]