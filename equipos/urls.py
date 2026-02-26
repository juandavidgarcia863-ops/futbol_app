from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('realmadrid/', views.realmadrid, name='realmadrid'),
    path('liverpool/', views.liverpool, name='liverpool'),
    path('manchester/', views.manchester, name='manchester'),
]