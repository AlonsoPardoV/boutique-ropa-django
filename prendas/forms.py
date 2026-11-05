
from django import forms
from decimal import Decimal
from .models import Prenda


CATEGORIAS = [
    'Polera', 'Camisa', 'Pantalón', 'Short', 'Falda',
    'Vestido', 'Chaqueta', 'Abrigo', 'Calzado', 'Accesorio'
]

TALLAS = ['XS', 'S', 'M', 'L', 'XL', '2XL']


class PrendaForm(forms.ModelForm):

    class Meta:
        model = Prenda
        fields = [
            'nombre',
            'categoria',
            'talla',
            'color',
            'precio',
            'stock',
            'marca',
            'descripcion',
        ]

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()

        if len(nombre) < 3:
            raise forms.ValidationError(
                'El nombre debe tener al menos 3 caracteres.'
            )

        if len(nombre) > 60:
            raise forms.ValidationError(
                'El nombre no puede superar los 60 caracteres.'
            )

        return nombre

    def clean_categoria(self):
        categoria = self.cleaned_data['categoria']

        if categoria not in CATEGORIAS:
            raise forms.ValidationError('Selecciona una categoría válida.')

        return categoria

    def clean_talla(self):
        talla = self.cleaned_data['talla']

        if talla not in TALLAS:
            raise forms.ValidationError('Selecciona una talla válida.')

        return talla

    def clean_color(self):
        color = self.cleaned_data['color'].strip()

        if len(color) < 2 or len(color) > 30:
            raise forms.ValidationError(
                'El color debe tener entre 2 y 30 caracteres.'
            )

        return color

    def clean_precio(self):
        precio = self.cleaned_data['precio']

        if precio < Decimal('1') or precio > Decimal('1000000'):
            raise forms.ValidationError(
                'El precio debe estar entre $1 y $1.000.000.'
            )

        if precio != precio.to_integral_value():
            raise forms.ValidationError(
                'El precio debe ser un número entero.'
            )

        return precio

    def clean_stock(self):
        stock = self.cleaned_data['stock']

        if stock < 0 or stock > 9999:
            raise forms.ValidationError(
                'El stock debe estar entre 0 y 9999.'
            )

        return stock

    def clean_marca(self):
        marca = self.cleaned_data['marca'].strip()

        if len(marca) < 2 or len(marca) > 30:
            raise forms.ValidationError(
                'La marca debe tener entre 2 y 30 caracteres.'
            )

        return marca

    def clean_descripcion(self):
        descripcion = self.cleaned_data.get('descripcion', '').strip()

        if len(descripcion) > 500:
            raise forms.ValidationError(
                'La descripción no puede superar los 500 caracteres.'
            )

        return descripcion
