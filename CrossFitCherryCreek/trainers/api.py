from rest_framework.viewsets import ModelViewSet

from core.api_permissions import StaffCanWriteOrReadOnly
from .models import Trainer
from .serializers import TrainerSerializer


class TrainerViewSet(ModelViewSet):
    queryset = Trainer.objects.filter(active=True)
    serializer_class = TrainerSerializer
    permission_classes = [StaffCanWriteOrReadOnly]
