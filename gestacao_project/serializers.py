from rest_framework import serializers
from .models import SemanaInfo

class SemanaInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SemanaInfo
        fields = '__all__'