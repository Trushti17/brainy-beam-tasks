from rest_framework.viewsets import ModelViewSet
from .models import FitnessProgram
from .serializers import FitnessProgramSerializer
class FitnessProgramViewSet(ModelViewSet):
    queryset = FitnessProgram.objects.filter(active=True)
    serializer_class = FitnessProgramSerializer
