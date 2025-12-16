from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Publication(models.Model):
    title = models.CharField(max_length=255)
    authors = models.ManyToManyField(User)
    journal = models.CharField(max_length=255)
    year = models.PositiveIntegerField()
    doi = models.URLField(blank=True)
    STATUS_CHOICES = [
        ('draft', 'В подготовке'),
        ('submitted', 'Отправлена'),
        ('published', 'Опубликована')
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    related_experiments = models.ManyToManyField('experiments.Experiment', blank=True)
    preprint = models.FileField(upload_to='preprints/', blank=True)
    published_article = models.FileField(upload_to='articles/', blank=True)