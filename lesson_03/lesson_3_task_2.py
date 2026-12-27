from smartphone import Smartphone

catalog = []

phone1 = Smartphone("Samsung", "Galaxy A26", "+79998882255")
phone2 = Smartphone("iphone", "Promax", "+78625495178")
phone3 = Smartphone("Vivo", "Y36", "+79996657744")
phone4 = Smartphone("Redmi", "note 15", "+79862872655")
phone5 = Smartphone("Nokia", "3208 classic", "+76666666666")

catalog.append(phone1)
catalog.append(phone2)
catalog.append(phone3)
catalog.append(phone4)
catalog.append(phone5)

for phone in catalog:
    print(phone.brand, "-", phone.model, ".", phone.number)
