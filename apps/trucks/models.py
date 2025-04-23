from django.db import models


class TypeTruck(models.Model):
    name = models.CharField("Tipo de camion", max_length=100, unique=True)

    class Meta:
        verbose_name = "Tipo de camion"

    def __str__(self):
        return self.name


class TypeDischarge(models.Model):
    name = models.CharField("Tipo de descarga", max_length=100, unique=True)

    class Meta:
        verbose_name = "Tipo de descarga"

    def __str__(self):
        return self.name


class Truck(models.Model):
    brand = models.CharField("Marca", max_length=255)
    capacity = models.DecimalField("capacidad de transportación", max_digits=6, decimal_places=2)
    registration = models.CharField("Chapa", max_length=6, unique=True)
    tara = models.DecimalField("Tara", max_digits=6, decimal_places=2)
    is_active = models.BooleanField("Activo", default=True)
    is_proprietary = models.BooleanField("Medio propio", default=True)
    type_truck = models.ForeignKey(TypeTruck, verbose_name="Tipo de camión", on_delete=models.PROTECT)
    type_discharge = models.ForeignKey(TypeDischarge, verbose_name="Tipo de descarga", on_delete=models.PROTECT)

    class Meta:
        verbose_name = "Camión"

    def __str__(self):
        return self.brand
