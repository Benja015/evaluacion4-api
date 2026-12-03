from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_frontend, name='frontend'),
    path('productos/', views.producto_lista, name='producto_lista'),
    path('productos/<int:pk>/', views.producto_detalle, name='producto_detalle'),
]