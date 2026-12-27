from address import Address
from mailing import Mailing

to_address = Address("355008", "Ставрополь", "Гражданская", "9", "16")
from_address = Address("355035", "Ставрополь", "Дзержинского", "305", "2")
my_mailing = Mailing(to_address, from_address, 236, "3550354551518")

my_mailing.to_address.index
my_mailing.to_address.city
my_mailing.to_address.street
my_mailing.to_address.house
my_mailing.to_address.flat
my_mailing.from_address.index
my_mailing.from_address.city
my_mailing.from_address.street
my_mailing.from_address.house
my_mailing.from_address.flat
my_mailing.track
my_mailing.cost

print(
    "Отправление", my_mailing.track,
    "из", my_mailing.from_address.index, ",", my_mailing.from_address.city,
    ",", my_mailing.from_address.street, ",", my_mailing.from_address.house,
    "-", my_mailing.from_address.flat, "в", my_mailing.to_address.index, ",",
    my_mailing.to_address.city, ",", my_mailing.to_address.street, ",",
    my_mailing.to_address.house, "-", my_mailing.to_address.flat, ".",
    "Стоимость", my_mailing.cost, "рублей")
