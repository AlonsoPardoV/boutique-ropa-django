from rest_framework import viewsets
from .models import Prenda
from .serializers import PrendaSerializer


class PrendaViewSet(viewsets.ModelViewSet):
    """API REST de prendas: GET (lista/detalle), POST, PUT y DELETE."""
    queryset = Prenda.objects.all().order_by('id')
    serializer_class = PrendaSerializer
    http_method_names = ['get', 'post', 'put', 'delete', 'head', 'options']
    # Autenticación/permisos: se configuran aquí (authentication_classes,
    # permission_classes) o en REST_FRAMEWORK de settings.py.
