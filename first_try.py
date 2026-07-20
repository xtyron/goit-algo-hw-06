from collections import UserDict
import re

class Field:
    def __init__(self, value):
        self.value = value


    def __str__(self):
        return str(self.value)

class Name(Field):
		pass

class Phone(Field):

    pattern = r"\d{10}"

    def __init__(self, value):
        if not re.fullmatch(self.pattern, value):
              raise ValueError("Phone number must contain 10 symbols")

        super().__init__(value)
    


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number : str):
        self.phones.append(Phone(phone_number))


    def remove_phone(self, phone_number : str):
        try:
            self.phones.remove(self.find_phone(phone_number))
        except ValueError:
             print(f"Phone \"{phone_number}\" not found")


    def edit_phone(self, phone_number_old : str, phone_number_new : str):
        
        find_phone_result = self.find_phone(phone_number_old)

        if find_phone_result is not None:
            self.remove_phone(find_phone_result)
            self.add_phone(phone_number_new)
        else:
            raise ValueError("Old number not found")


    def find_phone(self, phone_number : str):
        for i_phone in self.phones:
             if i_phone.value == phone_number:
                  return i_phone            # Phone object
        return None
          


    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):


    def add_record(self, record : Record):
           self.data[record.name.value] = record


    def find(self, name):
        for key, record in self.data.items():
             if key == name:
                return record
        return None
    

    def delete(self, name):
        if name in self.data:
            del self.data[name]


    def __str__(self):
        if not self.data:
            return "Address book is empty."

        return "\n".join(str(record) for record in self.data.values())

         

# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
     
print(book)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

# Видалення запису Jane
book.delete("Jane")
           