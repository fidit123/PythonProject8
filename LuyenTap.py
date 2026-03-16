#BAI1
weight = float(input("Nhập cân nặng (kg): "))
height = float(input("Nhập chiều cao (m): "))

bmi = weight / (height * height)

print(f"BMI của bạn là: {bmi:.2f}")

#BAI2

so = input("Nhập một số: ")

tong = 0
for ky_tu in so:
    if ky_tu.isdigit():
        tong += int(ky_tu)

print(f"Tổng các chữ số = {tong}")

#BAI3

ten = input("Nhập họ và tên: ").strip()

ten_chuan = ten.title()

print("Tên sau khi chuẩn hóa:", ten_chuan)

#BAI4

chuoi = input("Nhập một chuỗi bất kỳ: ")

hoa = 0
thuong = 0
so = 0
dacbiet = 0
khoangtrang = 0
nguyenam = 0
phuam = 0

nguyen_am = "aeiouAEIOU"

for c in chuoi:
    if c.isupper():
        hoa += 1
    elif c.islower():
        thuong += 1
    elif c.isdigit():
        so += 1
    elif c.isspace():
        khoangtrang += 1
    else:
        dacbiet += 1

    if c in nguyen_am:
        nguyenam += 1
    elif c.isalpha() and c not in nguyen_am:
        phuam += 1

print(f"Chữ cái in hoa     : {hoa}")
print(f"Chữ cái in thường  : {thuong}")
print(f"Chữ số             : {so}")
print(f"Ký tự đặc biệt     : {dacbiet}")
print(f"Khoảng trắng       : {khoangtrang}")
print(f"Nguyên âm          : {nguyenam}")
print(f"Phụ âm             : {phuam}")


#BAI5
class User:
    def __init__(self, id):
        self._id = id

    @property
    def id(self):
        return self._id


u = User(1001)
print(u.id)

#BAI6

class Product:
    def __init__(self, price=0.0):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Giá phải lớn hơn 0!")
        self._price = value

    def __str__(self):
        return f"Product(price={self.price:.2f} VND)"



sp = Product(250000)
print(sp)


sp.price = 350000
print(sp)

#BAI7

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, chuoi):

        ten, tuoi = chuoi.split("-")
        return cls(ten.strip(), int(tuoi.strip()))

    def __str__(self):
        return f"{self.name}, {self.age} tuổi"


p1 = Person("Lan", 25)
print(p1)

p2 = Person.from_string(" Nam - 20 ")
print(p2)

#BAI8

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


# Test
v1 = Vector(3, 4)
v2 = Vector(1, 7)

v3 = v1 + v2
print(v3)

print(v1 + Vector(5, -2))