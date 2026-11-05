from django.urls import path

from .auth_views import LoginView, LogoutView, PerfilView
from .auth_web_views import login_web, logout_web, registro_web

urlpatterns = [
    # Autenticación API
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('perfil/', PerfilView.as_view(), name='perfil_api'),
    path('web/registro/', registro_web, name='registro_web'),

    # Autenticación visual de la tienda
    path('web/login/', login_web, name='login_web'),
    path('web/logout/', logout_web, name='logout_web'),
]
