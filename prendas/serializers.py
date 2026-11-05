from rest_framework import serializers
from .models import Prenda
from decimal import Decimal

# Opciones permitidas (el modelo no las define, se fijan aquí para la API)
CATEGORIAS = ['Polera', 'Camisa', 'Pantalón', 'Short', 'Falda', 'Vestido',
              'Chaqueta', 'Abrigo', 'Calzado', 'Accesorio']
TALLAS = ['XS', 'S', 'M', 'L', 'XL', '2XL']

CAMPOS_TEXTO = ['nombre', 'categoria', 'talla', 'color', 'marca', 'descripcion']


class PrendaSerializer(serializers.ModelSerializer):
    nombre = serializers.CharField(min_length=3, max_length=60)
    categoria = serializers.ChoiceField(choices=CATEGORIAS)
    talla = serializers.ChoiceField(choices=TALLAS)
    color = serializers.CharField(min_length=2, max_length=30)
    # Pesos chilenos: sin decimales. Mínimo 1 porque el modelo ya exige > 0.
    precio = serializers.DecimalField(
        max_digits=7,
        decimal_places=0,
        min_value=Decimal('1'),
        max_value=Decimal('1000000')
)
    stock = serializers.IntegerField(min_value=0, max_value=9999)
    marca = serializers.CharField(min_length=2, max_length=30)
    descripcion = serializers.CharField(
        max_length=500, required=False, allow_blank=True)

    class Meta:
        model = Prenda
        fields = ['id', 'nombre', 'categoria', 'talla', 'color',
                  'precio', 'stock', 'marca', 'descripcion']

    def to_internal_value(self, data):
        # Rechaza campos no reconocidos y textos que no vengan como string JSON
        if not isinstance(data, dict):
            return super().to_internal_value(data)  # error estándar de DRF
        errores = {}
        for campo in data:
            if campo not in self.fields or self.fields[campo].read_only:
                errores[campo] = 'Campo no permitido.'
        for campo in CAMPOS_TEXTO:
            if campo in data and not isinstance(data[campo], str):
                errores[campo] = 'Debe ser un texto.'
        if errores:
            raise serializers.ValidationError(errores)
        return super().to_internal_value(data)
