from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from django.utils import timezone


class Prenda(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    talla = models.CharField(max_length=20)
    color = models.CharField(max_length=50)

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    stock = models.PositiveIntegerField(
        validators=[MinValueValidator(0)]
    )

    marca = models.CharField(max_length=50)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class SesionUsuario(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sesiones'
    )
    session_key = models.CharField(max_length=40)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_expiracion = models.DateTimeField()
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Sesión de usuario'
        verbose_name_plural = 'Sesiones de usuarios'

    def __str__(self):
        return f'{self.usuario.username} - {self.session_key[:8]}'

    def esta_vigente(self):
        return self.activa and self.fecha_expiracion > timezone.now()
