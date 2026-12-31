from rest_framework.viewsets import ModelViewSet
from .models import FitnessClass
from .serializers import FitnessClassSerializer
class FitnessClassViewSet(ModelViewSet):
    queryset = FitnessClass.objects.select_related("trainer").all()
    serializer_class = FitnessClassSerializer
