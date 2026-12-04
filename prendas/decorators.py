import functools
from django.shortcuts import redirect
from django.utils import timezone
from .models import SesionUsuario


def sesion_activa_requerida(view_func):
    @functools.wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login_web')

        session_key = request.session.session_key
        if not session_key:
            return redirect('login_web')

        sesion = SesionUsuario.objects.filter(
            usuario=request.user,
            session_key=session_key,
            activa=True,
            fecha_expiracion__gt=timezone.now()
        ).first()

        if sesion is None:
            return redirect('login_web')

        return view_func(request, *args, **kwargs)
    return wrapper
