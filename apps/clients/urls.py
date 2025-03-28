from django.urls import path, include
from rest_framework import routers

from apps.clients.views import ClientViewSets, CurrencyViewSet, BankViewSet

router = routers.DefaultRouter(trailing_slash=False)

router.register('clients', ClientViewSets, 'clients')
router.register('bank', BankViewSet, 'bank')
router.register('currency', CurrencyViewSet, 'currency')


urlpatterns = [
    path('', include(router.urls)),
]
