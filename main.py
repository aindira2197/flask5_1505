contacts = {}

contacts["Ali"] = "998901111111"
contacts["Vali"] = "998902222222"
contacts["Sami"] = "998903333333"

for name, phone in contacts.items():
    print(name, phone)

search = input("Ism kiriting: ")

if search in contacts:
    print("Raqam:", contacts[search])
else:
    print("Topilmadi")

contacts["Ali"] = "998909999999"

print("Yangilangan kontaktlar:")

for name, phone in contacts.items():
    print(name, phone)
