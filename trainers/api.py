from rest_framework.viewsets import ModelViewSet
from .models import Trainer
from .serializers import TrainerSerializer
class TrainerViewSet(ModelViewSet):
    queryset = Trainer.objects.filter(active=True)
    serializer_class = TrainerSerializer
