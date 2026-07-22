from django.shortcuts import render, redirect

from inventario.models import *


# Create your views here.

def base(request):
    productos = Producto.objects.all()
    stock = Producto.objects.count()
    proveedores = Proveedor.objects.count()
    categorias = Categoria.objects.count()
    return render(request, 'base.html', {'productos': productos, 'stock': stock, 'proveedores': proveedores, 'categorias': categorias})


def productos(request):
    productoss = Producto.objects.all()
    return render(request, 'productos.html', {'productoss': productoss})

def proveedores(request):
    proveedoress = Proveedor.objects.all()

    return  render(request, 'proveedores.html', {'proveedores': proveedoress})

def agregar_productos(request):
    if request.method == "POST":

        codigo        = request.POST["codigo"]
        nombre        = request.POST["nombre"]
        descripcion   = request.POST["descripcion"]
        categoria     = request.POST["categoria"]
        marca         = request.POST["marca"]
        proveedor     = request.POST["proveedor"]
        precio_compra = request.POST["precio_compra"]
        precio_venta  = request.POST["precio_venta"]
        stock         = request.POST["stock"]
        stock_minimo  = request.POST["stock_minimo"]
        imagen        = request.FILES["imagen"]

        Producto.objects.create(
           codigo        = codigo       ,
           nombre        = nombre       ,
           descripcion   = descripcion  ,
           categoria     = categoria    ,
           marca         = marca        ,
           proveedor     = proveedor    ,
           precio_compra = precio_compra,
           precio_venta  = precio_venta ,
           stock         = stock        ,
           stock_minimo  = stock_minimo ,
           imagen        = imagen
        )

        return redirect("productos")
    categoriass = Categoria.objects.all()
    productoss = Producto.objects.all()
    proveedoress = Proveedor.objects.all()
    marcass = Marca.objects.all()
    return render(request, "agregar_producto.html", {'categorias' : categoriass, 'marcas' : marcass, 'proveedores' : proveedoress, 'productos' : productoss})
def wip(request):
    return  render(request, 'wip.html')