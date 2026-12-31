from rest_framework.viewsets import ModelViewSet

from core.api_permissions import StaffCanWriteOrReadOnly
from .models import FitnessClass
from .serializers import FitnessClassSerializer


class FitnessClassViewSet(ModelViewSet):
    queryset = FitnessClass.objects.select_related("trainer").all()
    serializer_class = FitnessClassSerializer
    permission_classes = [StaffCanWriteOrReadOnly]
