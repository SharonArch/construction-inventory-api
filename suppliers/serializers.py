from rest_framework import serializers
from .models import Supplier, SupplierMaterial

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = '__all__'
