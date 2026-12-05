"""Views auxiliares da aplicação."""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    """Endpoint de verificação de saúde da API."""
    _ = request
    return Response(
        {
            "status": "ok",
            "service": "django-quickproject-cicd",
            "version": "1.1.0",
        },
        status=200,
    )
