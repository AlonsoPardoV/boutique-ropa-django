from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated


class PerfilView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'mensaje': 'Acceso autorizado.',
            'usuario': request.user.username,
            'email': request.user.email
        }, status=status.HTTP_200_OK)
