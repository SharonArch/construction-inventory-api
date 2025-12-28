from django.db import models
from materials.models import Material

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    materials = models.ManyToManyField(Material, through='SupplierMaterial')

    def __str__(self):
        return self.name

class SupplierMaterial(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    material = models.ForeignKey(Material, on_delete=models.CASCADE)
    supply_price = models.DecimalField(max_digits=10, decimal_places=2)
