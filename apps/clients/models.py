from django.db import models

# Create your models here.

class Bank(models.Model):
    name = models.CharField("Nombre del banco", max_length=255, unique=True)

    class Meta:
        verbose_name = "Banco"

    def __str__(self):
        return self.name

class Currency(models.Model):
    type = models.CharField("Tipo de moneda", max_length=100, unique=True)

    class Meta:
        verbose_name = "Moneda"

    def __str__(self):
        return self.type




class Client(models.Model):
    name = models.CharField("Nombre", max_length=255)
    code = models.CharField("Código REUP", max_length=20, unique=True)
    account_number = models.CharField("Número de cuenta", unique=True, max_length=20)
    phone = models.CharField("Número de telefono", max_length=20)
    branch = models.CharField("Sucursal", max_length=255)
    province = models.CharField("Provincia", max_length=255)
    is_active = models.BooleanField("Activo", default=True)
    bank = models.ForeignKey(to=Bank, on_delete=models.CASCADE)
    currency = models.ForeignKey(to=Currency, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Cliente"

    def __str__(self):
        return self.name



