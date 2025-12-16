from django.db import models
from django.contrib.auth import get_user_model
import jsonfield

User = get_user_model()

class Experiment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    equipment = models.ForeignKey('equipment.Equipment', on_delete=models.PROTECT)
    date_time = models.DateTimeField()
    experiment_name = models.CharField(max_length=255)
    samples_materials = models.TextField()
    parameters = jsonfield.JSONField(default={})
    objective = models.TextField()
    draft = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)