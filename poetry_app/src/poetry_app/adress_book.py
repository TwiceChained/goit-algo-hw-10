from collections import UserDict
from datetime import datetime, date, timedelta

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass



class Phone(Field):
    def __init__(self, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Incorrect phone number format. Number should be 10 digits long")
        super().__init__(value)



class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y")
            self.value = value.strip()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")




class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_birthday(self, str_date):
        self.birthday = Birthday(str_date)

    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)

    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if not phone:
            raise ValueError("Old phone not found")
        phone.value = Phone(new_phone).value

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}, birthday: {self.birthday.value if self.birthday else 'N/A'}"

   


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name_str):
        return self.data.get(name_str)

    def delete(self, name_str):
        if name_str in self.data:
            del self.data[name_str]

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values()) 

    def get_upcoming_birthdays(self, days=7):
        today = date.today()
        out = []
        for record in self.data.values():
            if record.birthday is None:
                continue
            birthday = datetime.strptime(record.birthday.value, "%d.%m.%Y").date()
            b_this = birthday.replace(year=today.year)
            if b_this < today:
                b_this = b_this.replace(year=today.year + 1)
            diff = (b_this - today).days
            if 0 <= diff <= days:
                greet = b_this
                while greet.weekday() >= 5:  # 5=сб, 6=нд
                    greet += timedelta(days=1)
                out.append({"name": record.name.value, "birthday": greet.strftime("%d.%m.%Y")})
        return out