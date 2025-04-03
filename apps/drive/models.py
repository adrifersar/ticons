from django.db import models
from apps.trucks.models import Truck


class Drive(models.Model):
    name = models.CharField("nombre", max_length=100)
    last_names = models.CharField("apellidos", max_length=200)
    drive_license = models.CharField("licencia de conducción", max_length=11, unique=True)
    identity_card = models.CharField("carnet de identidad", max_length=11, unique=True)
    is_active = models.BooleanField("estado", default=True)
    trucks = models.ManyToManyField(to=Truck, verbose_name="lista de camiones")

    class Meta:
        verbose_name = "chofer"

    def __str__(self):
        return f'{self.name} {self.last_names}'
