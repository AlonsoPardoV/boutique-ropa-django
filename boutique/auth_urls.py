from django.urls import path

from .auth_views import LoginView, LogoutView
from .auth_web_views import login_web, logout_web

urlpatterns = [
    # Autenticación API
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Autenticación visual de la tienda
    path('web/login/', login_web, name='login_web'),
    path('web/logout/', logout_web, name='logout_web'),
]
