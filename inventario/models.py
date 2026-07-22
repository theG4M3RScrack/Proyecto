from django.db import models

# Create your models here.

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Marca(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Proveedor(models.Model):
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion = models.TextField()
    def __str__(self):
        return self.nombre

class Producto(models.Model):

    codigo = models.CharField(max_length=20)

    nombre = models.CharField(max_length=150)

    descripcion = models.TextField(blank=True)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE
    )

    marca = models.ForeignKey(
        Marca,
        on_delete=models.CASCADE
    )

    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.CASCADE
    )

    precio_compra = models.DecimalField(max_digits=10, decimal_places=2)

    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)

    stock = models.IntegerField(default=0)

    stock_minimo = models.IntegerField(default=5)

    imagen = models.ImageField(upload_to="productos/", blank=True)

    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre