from django.urls import path
from . import views


urlpatterns = [
    path('', views.base, name='base'),
    path('productos/', views.productos, name='productos'),
    path('proveedores/', views.proveedores, name='proveedores'),
    path('agregar_producto/', views.agregar_productos, name='agregar_producto'),
    path('wip/', views.wip, name='wip'),
]