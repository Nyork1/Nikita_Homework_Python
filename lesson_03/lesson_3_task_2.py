from smartphone import Smartphone


catalog = [Smartphone("Apple", "iPhone18", "+79911112233"),
           Smartphone("Samsung", "Galaxy S24", "+79942223344"),
           Smartphone("Xiaomi", "14 Pro", "+79923334455"),
           Smartphone("Huawai", "Pura 70 pro", "+70694445566"),
           Smartphone("Nothing", "Phone 2", "+79695556677"), ]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
