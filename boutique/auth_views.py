
from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        # Validar que los campos estén completos
        if not username or not password:
            return Response(
                {'error': 'Debes ingresar usuario y contraseña.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Verificar las credenciales
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is None:
            return Response(
                {'error': 'Usuario o contraseña incorrectos.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Crear o recuperar el token del usuario
        token, created = Token.objects.get_or_create(user=user)

        return Response(
            {
                'mensaje': 'Inicio de sesión exitoso.',
                'token': token.key,
                'usuario': user.username
            },
            status=status.HTTP_200_OK
        )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Eliminar el token del usuario
        request.user.auth_token.delete()

        return Response(
            {'mensaje': 'Sesión cerrada correctamente.'},
            status=status.HTTP_200_OK
        )

class PerfilView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'mensaje': 'Acceso autorizado.',
            'usuario': request.user.username,
            'email': request.user.email
        }, status=status.HTTP_200_OK)