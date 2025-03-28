from factory.django import DjangoModelFactory
from factory import Faker, SubFactory
from .models import Client, Bank, Currency


class BankFactory(DjangoModelFactory):
    class Meta:
        model = Bank

    name = Faker('text', max_nb_chars=25)


class CurrencyFactory(DjangoModelFactory):
    class Meta:
        model = Currency

    type = Faker('currency_name')


class ClientFactory(DjangoModelFactory):
    class Meta:
        model = Client

    name = Faker('name')
    code = Faker('swift8')
    account_number = Faker('bban')
    phone = Faker('phone_number')
    branch = Faker('text', max_nb_chars=25)
    province = Faker('text', max_nb_chars=25)
    is_active = Faker('boolean')
    bank = SubFactory(BankFactory)
    currency = SubFactory(CurrencyFactory)
