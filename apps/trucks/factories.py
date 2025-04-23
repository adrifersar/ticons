from factory.django import DjangoModelFactory
from factory import Faker, LazyFunction, SubFactory
from .models import Truck, TypeTruck, TypeDischarge
import random


class TypeTruckFactory(DjangoModelFactory):
    class Meta:
        model = TypeTruck

    name = Faker('name')


class TypeDischargeFactory(DjangoModelFactory):
    class Meta:
        model = TypeDischarge

    name = Faker('name')


class TruckFactory(DjangoModelFactory):
    class Meta:
        model = Truck

    brand = Faker('company')
    capacity = Faker('pydecimal', left_digits=4, right_digits=2, positive=True)
    registration = LazyFunction(
        lambda: ''.join(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for i in range(1)) +
                ''.join(random.choice('0123456789') for i in range(5)))
    tara = Faker('pydecimal', left_digits=4, right_digits=2, positive=True)
    is_active = Faker('boolean')
    is_proprietary = Faker('boolean')
    type_truck = SubFactory(TypeTruckFactory)
    type_discharge = SubFactory(TypeDischargeFactory)
