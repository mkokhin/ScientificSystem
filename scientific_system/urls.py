# scientific_system/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView  # Добавьте этот импорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('equipment/', include('equipment.urls')),
    path('experiments/', include('experiments.urls')),
    path('publications/', include('publications.urls')),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),  # Добавил домашнюю страницу
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)  # Исправил STATIC
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)    # Исправил MEDIA