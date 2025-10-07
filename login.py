users = []

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

while True:
    name = input('Podaj swoje imie: ')
    age = input('Podaj swoj wiek: ')
    if any(u.name == name for u in users):
        print('Taki uzytkownik juz istnieje!')
        continue
    else:
        new_user = User(name, age)
        users.append(new_user)
        print('Dodano uzytkownika')
        user_continue = int(input('Czy chcesz kontynuować? 1 = tak, 0 = nie' ))
        if user_continue == 1:
            continue
        else:
            break
    