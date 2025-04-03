from django.urls import path, include
from rest_framework import routers

from apps.driver.views import DriveViewSets

router = routers.DefaultRouter(trailing_slash=False)

router.register('drivers', DriveViewSets, 'drivers')

urlpatterns = [
    path('', include(router.urls)),
]
