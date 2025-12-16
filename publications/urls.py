from django.urls import path
from .views import publication_list, add_publication

urlpatterns = [
    path('', publication_list, name='publication-list'),
    path('add/', add_publication, name='publication-add'),
]