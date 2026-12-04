from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from prendas.views import inicio
from prendas.api_views import PrendaViewSet

router = DefaultRouter()
router.register('prendas', PrendaViewSet, basename='api-prenda')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('prendas/', include('prendas.urls')),

    # Rutas de autenticacion
    path('auth/', include('boutique.auth_urls')),

    # Documentacion Swagger / OpenAPI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
