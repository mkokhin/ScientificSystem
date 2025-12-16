from django.urls import path
from .views import equipment_list, equipment_detail

urlpatterns = [
    path('', equipment_list, name='equipment-list'),
    path('<int:id>/', equipment_detail, name='equipment-detail'),
]