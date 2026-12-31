from rest_framework import serializers

from .models import FitnessClass


class FitnessClassSerializer(serializers.ModelSerializer):
    trainer_name = serializers.CharField(source="trainer.name", read_only=True)

    class Meta:
        model = FitnessClass
        fields = [
            "id",
            "title",
            "trainer",
            "trainer_name",
            "starts_at",
            "duration_minutes",
            "capacity",
            "description",
        ]
