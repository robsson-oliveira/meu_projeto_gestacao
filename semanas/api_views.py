from rest_framework import viewsets
from .models import SemanaInfo
from .serializers import SemanaInfoSerializer

class SemanaInfoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SemanaInfo.objects.order_by('semana')
    serializer_class = SemanaInfoSerializer