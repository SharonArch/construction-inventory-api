from rest_framework.viewsets import ModelViewSet
from .models import Material
from .serializers import MaterialSerializer

class MaterialViewSet(ModelViewSet):
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        low_stock_items = Material.objects.filter(
            quantity__lte=models.F('low_stock_threshold')
        )
        serializer = self.get_serializer(low_stock_items, many=True)
        return Response(serializer.data)