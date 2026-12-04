from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .auth_views import PerfilView
from .auth_web_views import login_web, logout_web, registro_web

urlpatterns = [
    # JWT: obtener Access + Refresh tokens
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # JWT: renovar Access Token con Refresh Token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('perfil/', PerfilView.as_view(), name='perfil_api'),
    path('web/registro/', registro_web, name='registro_web'),

    # Autenticacion visual de la tienda
    path('web/login/', login_web, name='login_web'),
    path('web/logout/', logout_web, name='logout_web'),
]
