from django.db import models


class ConstructionSite(models.Model):
    name = models.CharField("Nombre de la obra", max_length=100, unique=True)
    address = models.CharField("Dirección de la obra", max_length=255)
    code = models.CharField("Código REUP", max_length=20, unique=True)
    distance = models.DecimalField("Distancia", max_digits=5, decimal_places=2)

    class Meta:
        verbose_name = "Obra en construcción"

    def __str__(self):
        return self.name
