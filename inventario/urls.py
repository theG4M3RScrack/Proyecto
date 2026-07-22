from django.urls import path
from . import views


urlpatterns = [
    path('', views.base, name='base'),
    path('productos/', views.productos, name='productos'),
    path('proveedores/', views.proveedores, name='proveedores'),
    path('agregar_producto/', views.agregar_productos, name='agregar_producto'),
    path('productos/eliminar/<int:page_id>/', views.eliminar_producto, name='eliminar_producto'),
    path('agregar_proveedor/', views.agregar_proveedor, name='agregar_proveedor'),
    path('edit/<int:page_id>/', views.editar_producto, name='editar_producto'),
    path('wip/', views.wip, name='wip'),
]