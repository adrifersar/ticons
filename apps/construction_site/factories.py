from factory.django import DjangoModelFactory
from factory import Faker
from apps.construction_site.models import ConstructionSite


class ConstructionSiteFactory(DjangoModelFactory):
    class Meta:
        model = ConstructionSite

    name = Faker('name')
    address = Faker('address')
    code = Faker('swift8')
    distance = Faker('pydecimal', left_digits=3, right_digits=2, positive=True)
