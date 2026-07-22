from django.contrib import admin

from inventario.models import Producto, Categoria, Marca, Proveedor

# Register your models here.
admin.site.register(Producto)
admin.site.register(Categoria)
admin.site.register(Marca)
admin.site.register(Proveedor)