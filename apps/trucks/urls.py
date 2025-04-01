from django.urls import path, include
from rest_framework import routers

from apps.trucks.views import TypeTruckViewSets, TypeDischargeViewSets, TruckViewSets

router = routers.DefaultRouter(trailing_slash=False)

router.register('type-truck', TypeTruckViewSets, 'type-truck')
router.register('type-discharge', TypeDischargeViewSets, 'type-discharge')
router.register('truck', TruckViewSets, 'truck')


urlpatterns = [
    path('', include(router.urls)),
]
