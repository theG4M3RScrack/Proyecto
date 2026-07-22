from django.shortcuts import render, redirect, get_object_or_404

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


from django.shortcuts import render, redirect
from .models import Producto, Categoria, Marca, Proveedor


def agregar_productos(request):
    if request.method == "POST":
        codigo = request.POST.get("codigo")
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        precio_compra = request.POST.get("precio_compra")
        precio_venta = request.POST.get("precio_venta")
        stock = request.POST.get("stock")
        stock_minimo = request.POST.get("stock_minimo")
        imagen = request.FILES.get("imagen")

        # Aquí recibimos los IDs numéricos enviados por el formulario
        categoria_id = request.POST.get("categoria")
        marca_id = request.POST.get("marca")
        proveedor_id = request.POST.get("proveedor")

        Producto.objects.create(
            codigo=codigo,
            nombre=nombre,
            descripcion=descripcion,
            precio_compra=precio_compra,
            precio_venta=precio_venta,
            stock=stock,
            stock_minimo=stock_minimo,
            imagen=imagen,

            # Usamos la sintaxis con '_id' para guardar el número directamente
            categoria_id=categoria_id,
            marca_id=marca_id,
            proveedor_id=proveedor_id
        )

        return redirect("productos")

    # Tu código de renderizado se mantiene igual
    categoriass = Categoria.objects.all()
    productoss = Producto.objects.all()
    proveedoress = Proveedor.objects.all()
    marcass = Marca.objects.all()
    return render(request, "agregar_producto.html", {
        'categorias': categoriass,
        'marcas': marcass,
        'proveedores': proveedoress,
        'productos': productoss
    })

def eliminar_producto(request, page_id):
    # Buscar el producto o lanzar error 404 si no existe
    producto = get_object_or_404(Producto, id=page_id)

    if request.method == "POST":
        # Eliminar el registro de la base de datos
        producto.delete()
        # Redirigir a la lista de productos
        return redirect("productos")

    # Si entran por GET, mostrar la pantalla de confirmación
    return render(request, "eliminar_producto.html", {"pagina": producto})
def agregar_proveedor(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        telefono = request.POST.get("telefono")
        correo = request.POST.get("correo")
        direccion = request.POST.get("direccion")

        Proveedor.objects.create(
            nombre=nombre,
            telefono=telefono,
            correo=correo,
            direccion=direccion
        )

        return redirect("proveedores")

    return render(request, "agregar_proveedor.html"

    )



def editar_producto(request, page_id):
    pagina = get_object_or_404(Producto, id=page_id)

    if request.method == "POST":
        # 1. Asignar los campos de texto y número directos
        pagina.codigo = request.POST.get("codigo")
        pagina.nombre = request.POST.get("nombre")
        pagina.descripcion = request.POST.get("descripcion")
        pagina.precio_compra = request.POST.get("precio_compra")
        pagina.precio_venta = request.POST.get("precio_venta")
        pagina.stock = request.POST.get("stock")
        pagina.stock_minimo = request.POST.get("stock_minimo")

        # 2. Asignar las llaves foráneas usando sus IDs
        pagina.categoria_id = request.POST.get("categoria")
        pagina.marca_id = request.POST.get("marca")
        pagina.proveedor_id = request.POST.get("proveedor")

        # 3. Validar la imagen (Solo se reemplaza si el usuario subió una nueva)
        nueva_imagen = request.FILES.get("imagen")
        if nueva_imagen:
            pagina.imagen = nueva_imagen

        # 4. Guardar los cambios en la base de datos
        pagina.save()
        return redirect("productos")

    # Mantenemos tus consultas para llenar los selectores
    categoriass = Categoria.objects.all()
    productoss = Producto.objects.all()
    proveedoress = Proveedor.objects.all()
    marcass = Marca.objects.all()

    return render(request, "editar_producto.html", {
        'categorias': categoriass,
        'marcas': marcass,
        'proveedores': proveedoress,
        'productos': productoss,
        'pagina': pagina  # Enviamos el producto actual a la plantilla
    })


def wip(request):
    return  render(request, 'wip.html')