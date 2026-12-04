from django.contrib import admin
from .models import Prenda, SesionUsuario


@admin.register(Prenda)
class PrendaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'talla', 'precio', 'stock', 'marca')


@admin.register(SesionUsuario)
class SesionUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'session_key', 'fecha_creacion', 'fecha_expiracion', 'activa')
    list_filter = ('activa',)
