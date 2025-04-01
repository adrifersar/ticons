from django.contrib import admin
from apps.clients.models import Client, Currency, Bank

admin.site.register(Client)
admin.site.register(Currency)
admin.site.register(Bank)
