from decimal import Decimal

from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria, Marca, Proveedor, Movimiento, Compra, DetalleCompra
from django.db.models import Q
from django.urls import reverse
from django.utils.text import slugify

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

def detalle_proveedor(request, page_id, page_slug):
    proveedor = get_object_or_404(Proveedor, id=page_id)
    return render(request, 'pagina_contenidos.html', {
        'objeto': proveedor,
        'tipo': 'proveedor'
    })

def agregar_productos(request):

    if request.method == "POST":

        codigo = request.POST.get("codigo")
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        precio_compra = request.POST.get("precio_compra")
        precio_venta = request.POST.get("precio_venta")
        stock = int(request.POST.get("stock"))
        stock_minimo = request.POST.get("stock_minimo")
        imagen = request.FILES.get("imagen")

        categoria_id = request.POST.get("categoria")
        marca_id = request.POST.get("marca")
        proveedor_id = request.POST.get("proveedor")

        producto = Producto.objects.create(
            codigo=codigo,
            nombre=nombre,
            descripcion=descripcion,
            precio_compra=precio_compra,
            precio_venta=precio_venta,
            stock=stock,
            stock_minimo=stock_minimo,
            imagen=imagen,
            categoria_id=categoria_id,
            marca_id=marca_id,
            proveedor_id=proveedor_id
        )

        Movimiento.objects.create(
            producto=producto,
            tipo='entrada',
            cantidad=stock,
            usuario=request.user,
            referencia='Registro inicial del producto'
        )

        return redirect("productos")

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

def editar_proveedor(request, page_id):
    pagina = get_object_or_404(Proveedor, id=page_id)

    if request.method == "POST":
        pagina.nombre = request.POST.get("nombre")
        pagina.telefono = request.POST.get("numero_telefonico")
        pagina.correo = request.POST.get("correo_electronico")
        pagina.direccion = request.POST.get("direccion")

        pagina.save()
        return redirect("proveedores")

    return render(request, "editar_proveedor.html", {
        'pagina': pagina
    })

def eliminar_proveedor(request, page_id):
    # Buscar el producto o lanzar error 404 si no existe
    pagina = get_object_or_404(Proveedor, id=page_id)

    if request.method == "POST":
        # Eliminar el registro de la base de datos
        pagina.delete()
        # Redirigir a la lista de productos
        return redirect("proveedores")

    # Si entran por GET, mostrar la pantalla de confirmación
    return render(request, "eliminar_proveedor.html", {"pagina": pagina})



def Marcas(request):
    marcass = Marca.objects.all()
    return render(request, 'marcas.html', {'marcass': marcass})

def agregar_marca(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        Marca.objects.create(
            nombre=nombre
        )
        return redirect("marcas")
    return render(request, "agregar_marca.html"
    )

def editar_marca(request, page_id):
    pagina = get_object_or_404(Marca, id=page_id)

    if request.method == "POST":
        pagina.nombre = request.POST.get("nombre")

        pagina.save()
        return redirect("marcas")

    return render(request, "editar_marca.html", {
        'pagina': pagina
    })

def eliminar_marca(request, page_id):
    # Buscar el producto o lanzar error 404 si no existe
    pagina = get_object_or_404(Marca, id=page_id)

    if request.method == "POST":
        # Eliminar el registro de la base de datos
        pagina.delete()
        # Redirigir a la lista de productos
        return redirect("marcas")

    # Si entran por GET, mostrar la pantalla de confirmación
    return render(request, "eliminar_marca.html", {"pagina": pagina})


def Categorias(request):
    categoriass = Categoria.objects.all()
    return render(request, 'categorias.html', {'categorias': categoriass})

def detalle_categoria(request, page_id, page_slug):
    categoria = get_object_or_404(Categoria, id=page_id)
    return render(request, 'pagina_contenidos.html', {
        'objeto': categoria,
        'tipo': 'categoria'
    })
def agregar_categoria(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        Categoria.objects.create(
            nombre=nombre,
            descripcion=descripcion
        )
        return redirect("categorias")
    return render(request, "agregar_categoria.html"
    )

def editar_categoria(request, page_id):
    pagina = get_object_or_404(Categoria, id=page_id)

    if request.method == "POST":
        pagina.nombre = request.POST.get("nombre")
        pagina.descripcion = request.POST.get("descripcion")

        pagina.save()
        return redirect("categorias")

    return render(request, "editar_categoria.html", {
        'pagina': pagina
    })

def eliminar_categoria(request, page_id):
    # Buscar el producto o lanzar error 404 si no existe
    pagina = get_object_or_404(Categoria, id=page_id)

    if request.method == "POST":
        # Eliminar el registro de la base de datos
        pagina.delete()
        # Redirigir a la lista de productos
        return redirect("categorias")

    # Si entran por GET, mostrar la pantalla de confirmación
    return render(request, "eliminar_categoria.html", {"pagina": pagina})

def Configuracion(request):
    return render(request, "configuracion.html")

def Usuarios(request):
    usuarios = User.objects.all()
    return render(request, "usuarios.html", {'usuarios': usuarios})

def buscar_productos(request):
    termino = request.GET.get("q", "")

    productos = Producto.objects.filter(
        Q(nombre__icontains=termino) |
        Q(codigo__icontains=termino)
    )[:5]

    resultados = []

    for producto in productos:
        resultados.append({
            "nombre": producto.nombre,
            "codigo": producto.codigo,
            "url": reverse(
                "producto_detalle",
                args=[producto.id, slugify(producto.nombre)]
            )
        })

    return JsonResponse(resultados, safe=False)

def nueva_compra(request, page_id, page_slug):

    producto = get_object_or_404(Producto, id=page_id)

    if request.method == "POST":

        cantidad = int(request.POST["cantidad"])
        precio = Decimal(request.POST["precio"])
        proveedor_id = request.POST["proveedor"]

        proveedor = get_object_or_404(Proveedor, id=proveedor_id)

        subtotal = cantidad * precio

        compra = Compra.objects.create(
            proveedor=proveedor,
            usuario=request.user,
            total=subtotal
        )

        DetalleCompra.objects.create(
            compra=compra,
            producto=producto,
            cantidad=cantidad,
            precio_compra=precio,
            subtotal=subtotal
        )

        producto.stock += cantidad
        producto.save()

        Movimiento.objects.create(
            producto=producto,
            tipo='entrada',
            cantidad=cantidad,
            usuario=request.user,
            referencia=f'Compra #{compra.id}'
        )

        return redirect(
            'nueva_compra',
            producto.id,
            page_slug
        )

    proveedores = Proveedor.objects.all()

    return render(
        request,
        'comprar_producto.html',
        {
            'producto': producto,
            'proveedores': proveedores
        }
    )
def movimientos(request):

    movimientos = Movimiento.objects.select_related(
        'producto',
        'usuario'
    ).order_by('-fecha')

    return render(
        request,
        'movimientos.html',
        {
            'movimientos': movimientos
        }
    )


def profile(request):
    usuario = request.user
    return render(request, 'perfil.html', {'usuario':usuario})
def wip(request):
    return  render(request, 'wip.html')