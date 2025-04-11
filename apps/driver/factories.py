from factory.django import DjangoModelFactory
from factory import Faker, LazyFunction, RelatedFactory, post_generation
from apps.driver.models import Drive
import random
from apps.trucks.factories import TruckFactory


class DriverFactory(DjangoModelFactory):
    class Meta:
        model = Drive

    name = Faker('name')
    last_names = Faker('last_name')
    drive_license = LazyFunction(lambda: ''.join(random.choice('1234567890') for i in range(11)))
    identity_card = LazyFunction(lambda: ''.join(random.choice('1234567890') for i in range(11)))
    is_active = Faker('boolean')


    # trucks = RelatedFactory(TruckFactory)
    @post_generation
    def trucks(self, create, extracted, **kwargs):
        if not create:
            return

        if extracted:
            for truck in extracted:
                self.trucks.add(truck)
        else:
            trucks = TruckFactory.create_batch(3)  # Crea 3 camiones por defecto
            self.trucks.add(*trucks)
