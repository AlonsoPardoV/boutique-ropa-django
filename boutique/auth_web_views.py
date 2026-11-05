from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

def login_web(request):

    # Si el usuario ya inició sesión, enviarlo a la tienda
    if request.user.is_authenticated:
        return redirect('inicio')

    error = None

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Iniciar sesión web
            auth_login(request, user)

            # Crear o recuperar su token
            Token.objects.get_or_create(user=user)

            return redirect('inicio')

        else:
            error = 'Usuario o contraseña incorrectos.'

    return render(request, 'prendas/login.html', {
        'error': error
    })


@require_POST
def logout_web(request):

    if request.user.is_authenticated:

        # Eliminar el token
        Token.objects.filter(user=request.user).delete()

        # Cerrar la sesión web
        auth_logout(request)

    return redirect('login_web')

def registro_web(request):

    if request.user.is_authenticated:
        return redirect('inicio')

    error = None

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not username or not email or not password or not confirm_password:
            error = 'Todos los campos son obligatorios.'

        elif User.objects.filter(username=username).exists():
            error = 'Este nombre de usuario ya está registrado.'

        elif password != confirm_password:
            error = 'Las contraseñas no coinciden.'

        else:
            try:
                validate_password(password)

                User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )

                return render(request, 'prendas/registro.html', {
                    'exito': 'Tu cuenta fue creada correctamente.'
                })

            except ValidationError as errores:
                error = ' '.join(errores.messages)

    return render(request, 'prendas/registro.html', {
        'error': error
    })