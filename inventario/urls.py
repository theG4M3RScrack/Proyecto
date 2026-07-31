from django.urls import path
from . import views


urlpatterns = [
    path('', views.base, name='base'),
    path('productos/', views.productos, name='productos'),
    path('productos/agregar_producto/', views.agregar_productos, name='agregar_producto'),
    path('productos/edit/<int:page_id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:page_id>/', views.eliminar_producto, name='eliminar_producto'),
    path('proveedores/', views.proveedores, name='proveedores'),
    path('proveedores/<int:page_id>/<slug:page_slug>/', views.detalle_proveedor, name='pagina_proveedor'),
    path('proveedores/agregar_proveedor/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedores/edit/<int:page_id>/', views.editar_proveedor, name='editar_proveedor'),
    path('proveedores/eliminar/<int:page_id>/', views.eliminar_proveedor, name='eliminar_proveedor'),
    path('marcas/', views.Marcas, name='marcas'),
    path('marcas/agregar_marca/', views.agregar_marca, name='agregar_marca'),
    path('marcas/edit/<int:page_id>/', views.editar_marca, name='editar_marca'),
    path('marcas/eliminar/<int:page_id>/', views.eliminar_marca, name='eliminar_marca'),
    path('categorias/', views.Categorias, name='categorias'),
    path('categorias/<int:page_id>/<slug:page_slug>/', views.detalle_categoria, name='pagina'),
    path('categorias/agregar_categoria/', views.agregar_categoria, name='agregar_categoria'),
    path('categorias/edit/<int:page_id>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/eliminar/<int:page_id>/', views.eliminar_categoria, name='eliminar_categoria'),

    path('comprar/<int:page_id>/<slug:page_slug>/', views.nueva_compra, name='nueva_compra'),


    path('usuarios/', views.Usuarios, name='usuarios'),
    path('movimientos/', views.movimientos, name='movimientos'),

    path('perfil/', views.profile, name='perfil'),
path(
    'buscar-productos/',
    views.buscar_productos,
    name='buscar_productos'
),
    path('wip/', views.wip, name='wip'),
]