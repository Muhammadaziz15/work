
# class Author:
    
#     def __init__(self, username):
#         self.username = username
        
        
#     def info(self):
#         return f"{self.username},"
    
# author = Author("Bob",)
# print(author.username)

# class Phone:
  
#     def __init__(self, brand):
#         self.brand = brand
        
#     def info(self):
#         return f"{self.brand}"
    
# phone = Phone("Звонок...")
# print(phone.brand)

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author

#     def info(self):
#         return f"{self.title} by {self.author}"

# book = Book("2009", "MUHAMMADAZIZ ATAJANOV")
# print(book.info())

# class School:
#     name = "IT School"

#     def show(self):
#         print(self.name)

# school = School()
# school.show()

# class Bird:
#     def fly(self):
#         return "Я летаю"

# class Parrot(Bird):
#     pass

# parrot = Parrot()
# print(parrot.fly())

# class Transport:
#     def move(self):
#         return "Передвижение"

# class Car(Transport):
#     def move(self):
#         return "Едет по дороге"

# class Person:
#     def __init__(self, name):
#         self.name = name

# class Student(Person):
#     def __init__(self, name, group):
#         super().__init__(name)
#         self.group = group

# student = Student("Алексей", "Группа A")
# print(f"Имя: {student.name}, Группа: {student.group}")

# class User:
#     def __init__(self, password):
#         self.__password = password

#     def get_password(self):
#         return self.__password

#     def set_password(self, new_password):
#         self.__password = new_password

# user = User("12345")
# print("Пароль первоначальный:", user.get_password())
# user.set_password("qwerty")
# print("Пароль после изменения:", user.get_password())


class SquareCalculator:
    """Калькулятор для вычисления квадрата числа."""
    @staticmethod
    def square(number):
        return number ** 2


# Вариант с пользовательским вводом:
user_number = int(input("Введите число: "))
print(f"Квадрат {user_number} равен {SquareCalculator.square(user_number)}")  

