from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

# Create your views here.
#def log_in(request):
#    return render(request, 'registration/login.html')

#def sign_up(request):
#   return render(request, 'registration/sign-up.html')

def sign_up(request):

    if request.method == "POST":

        usuario = request.POST["username"]
        correo = request.POST["email"]
        contrasena = request.POST["password1"]
        confirmar = request.POST["password2"]

        if contrasena != confirmar:

            return render(request,"registration/sign-up.html",{
                "error":"Las contraseñas no coinciden"
            })

        if User.objects.filter(username=usuario).exists() & User.objects.filter(email=correo).exists() & User.objects.filter(username=usuario).exists():
            return render(
                request,
                "registration/sign-up.html",
                {
                    "error": "Ese usuario ya existe."
                }
            )
        else :
            User.objects.create_user(

                username=usuario,
                email=correo,
                password=contrasena

            )

        return redirect("login")

    return render(request,"registration/sign-up.html")

def log_in(request):

    if request.method == "POST":

        usuario = request.POST["username"]
        contrasena = request.POST["password"]

        user = authenticate(

            request,

            username=usuario,

            password=contrasena

        )

        if user is not None:

            login(request, user)

            return redirect("base")

        else:

            return render(request,"registration/login.html",{
                "error":"Usuario o contraseña incorrectos"
            })

    return render(request,"registration/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")

def reset_password(request):

    if request.method == "POST":

        usuario = request.POST["username"]
        password1 = request.POST["password1"]
        password2 = request.POST["password2"]

        if password1 != password2:
            return render(request, "registration/reset_password.html", {
                "error": "Las contraseñas no coinciden."
            })

        try:
            user = User.objects.get(username=usuario)

            user.set_password(password1)
            user.save()

            return render(request, "registration/reset_password.html", {
                "success": "La contraseña se cambió correctamente."
            })

        except User.DoesNotExist:

            return render(request, "registration/reset_password.html", {
                "error": "Ese usuario no existe."
            })

    return render(request, "registration/reset_password.html")
