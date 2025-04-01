from django.urls import path, include
from rest_framework import routers

from apps.construction_site.views import ConstructionSiteViewSets

router = routers.DefaultRouter(trailing_slash=False)

router.register('construction-site', ConstructionSiteViewSets, 'construction-site')


urlpatterns = [
    path('', include(router.urls)),
]
