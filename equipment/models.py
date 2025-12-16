from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Equipment(models.Model):
    name = models.CharField(max_length=255)
    equipment_type = models.CharField(max_length=100)
    inventory_number = models.CharField(max_length=50)
    location = models.CharField(max_length=255)
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)