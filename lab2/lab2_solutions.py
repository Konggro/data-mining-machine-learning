# Lab 2 - Python Exercises Solutions
# Жагсаалт, давталт, функц, толь бичиг

print("="*60)
print("I. Жагсаалтын үндсэн үйлдлүүд")
print("="*60)

# Жагсаалт үүсгэх
numbers = [10, 20, 30, 40, 50]
fruits = ['алим', 'банана', 'лийр']

# numbers жагсаалтын эцэст 60 нэм
numbers.append(60)
print("60 нэмсний дараа:", numbers)

# fruits жагсаалтын эхэнд 'жүрж' нэм
fruits.insert(0, 'жүрж')
print("'жүрж' нэмсний дараа:", fruits)

# numbers-ээс 30-ыг устга
numbers.remove(30)
print("30 устгасны дараа:", numbers)

# fruits-н 2 дахь элементийг 'үзэм' болго
fruits[1] = 'үзэм'
print("2 дахь элементийг өөрчилсний дараа:", fruits)

# Хоёр жагсаалтыг нэгтгэсэн шинэ жагсаалт үүсгэ
combined = numbers + fruits
print("Нэгтгэсэн жагсаалт:", combined)

# numbers жагсаалтын урт болон нийлбэрийг хэвлэ
print("numbers-н урт:", len(numbers))
print("numbers-н нийлбэр:", sum(numbers))

print("\n" + "="*60)
print("II. For давталт ашиглах")
print("="*60)

# 1-10 хүртэл тоонуудын квадратыг хэвлэ
print("\n1-10 хүртэл тоонуудын квадрат:")
for i in range(1, 11):
    print(f"{i}^2 = {i**2}")

# Зөвхөн сондгой тоонуудын кубыг хэвлэ
print("\nСондгой тоонуудын куб:")
for i in range(1, 11):
    if i % 2 != 0:
        print(f"{i}^3 = {i**3}")

# 1-ээс 10 хүртэл тоонуудын нийлбэрийг ол
total = 0
for i in range(1, 11):
    total += i
print(f"\n1-10 хүртэл тоонуудын нийлбэр: {total}")

print("\n" + "="*60)
print("III. Тоо эсэхийг шалгах функц")
print("="*60)

def is_numeric(s):
    """Тэмдэгт мөр нь тоо эсэхийг шалгах функц"""
    try:
        float(s)
        return True
    except ValueError:
        return False

print(is_numeric('26587'))      # True
print(is_numeric('4.2365'))     # True
print(is_numeric('-12547'))     # True
print(is_numeric('00'))         # True
print(is_numeric('A001'))       # False
print(is_numeric('001'))        # True

print("\n" + "="*60)
print("IV. Жагсаалтын хуулбар ба заалт")
print("="*60)

a = ["Bat", "Bold", "Naraa", "Bolor"]

# a-г b-д хуулбарлах (copy)
b = a.copy()  # эсвэл b = a[:]
b[0] = "Dorj"

print("a жагсаалт:", a)
print("b жагсаалт:", b)
print("a болон b ялгаатай (b нь хуулбар)\n")

# a-н заалтыг c-д олгох (reference)
c = a
c[0] = "Erdene"

print("a жагсаалт:", a)
print("c жагсаалт:", c)
print("a болон c ижил (c нь a-н заалт)")

print("\n" + "="*60)
print("V. Жагсаалтын методууд")
print("="*60)

scores = [85, 92, 78, 90, 88, 95, 87]

print("Хамгийн өндөр оноо:", max(scores))
print("Хамгийн бага оноо:", min(scores))
print("Дундаж оноо:", sum(scores) / len(scores))
print("Эрэмбэлэгдсэн (өсөхөөр):", sorted(scores))
print("Эрэмбэлэгдсэн (буурахаар):", sorted(scores, reverse=True))

# 90-ээс дээш оноонуудын тоо
count_90_plus = len([score for score in scores if score >= 90])
print("90-ээс дээш оноонуудын тоо:", count_90_plus)

print("\n" + "="*60)
print("VI. Системийн огноо")
print("="*60)

import datetime

now = datetime.datetime.now()
print("Current date and time:")
print(now.strftime("%Y-%m-%d %H:%M:%S"))

# Огнооны утга тус бүрийг жагсаалтад нэмэх
date_parts = now.strftime("%Y-%m-%d %H:%M:%S.%f").replace('-', ' ').replace(':', ' ').replace('.', ' ').split()
print("Огнооны утгууд жагсаалтад:", date_parts)

print("\n" + "="*60)
print("VII. Функц үүсгэх")
print("="*60)

# Тэгш эсэхийг шалгах функц
def is_even(num):
    """Тоо тэгш эсэхийг шалгах"""
    return num % 2 == 0

print("8 тэгш үү?", is_even(8))
print("7 тэгш үү?", is_even(7))

# Lambda функц - квадрат зэрэг
numbers_for_square = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers_for_square))
print("\nЖагсаалтын квадрат (map ашиглан):", squared)

# Lambda функц - сондгой тоонуудыг шүүх
numbers_for_filter = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers_for_filter))
print("Сондгой тоонууд (filter ашиглан):", odd_numbers)

print("\n" + "="*60)
print("VIII. Багуудын жагсаалт")
print("="*60)

# 5 баг үүсгэх (ялгаатай тооны гишүүдтэй)
teams = [
    ['Bat', 'Bold', 'Saraa', 'Ganaa', 'Dulam'],
    ['Onon'],
    ['Solongo', 'Bulganaa']
]

print("Нэг жагсаалтад баг бүрийн мэдээллийг оруулсны дараа")
print(teams)

# Хамгийн их гишүүнтэй багийн тоог олох
max_size = max(len(team) for team in teams)
print(f"\nХамгийн их гишүүний тоо: {max_size}")

# Бусад багуудыг ижил тооны гишүүнтэй болгох
new_members = ['Saran', 'Saikhnaa', 'Zaya', 'Purev', 'Sarnai', 'Erdene', 'Khishgee']
member_index = 0

for team in teams:
    while len(team) < max_size:
        team.append(new_members[member_index])
        member_index += 1

print("\nБүх багийг ижил тооны гишүүдтэй болгосны дараа")
print(teams)

# Баг бүрийг эрэмбэлж хэвлэх
print("\nБаг бүрийг гишүүдийн нэрээр эрэмбэлж хэвлэх")
for team in teams:
    team.sort()
    for member in team:
        print(member)
    print()  # Хоосон мөр

print("="*60)
print("IX. Толь бичиг (Dictionary)")
print("="*60)

student = {
    'name': 'Бат',
    'age': 20,
    'major': 'Computer Science',
    'gpa': 3.5
}

# Оюутны нэр
print("Оюутны нэр:", student['name'])

# Бүх түлхүүр үгүүд
print("Бүх түлхүүр үгүүд:", list(student.keys()))

# Бүх утгууд
print("Бүх утгууд:", list(student.values()))

# year: 2 нэм
student['year'] = 2
print("year нэмсний дараа:", student)

# gpa-г 3.7 болго
student['gpa'] = 3.7
print("gpa өөрчилсний дараа:", student)

# Толь бичгийн хос бүрийг хэвлэх
print("\nТүлхүүр: утга хэлбэрээр:")
for key, value in student.items():
    print(f"{key}: {value}")

print("\n" + "="*60)
print("Бүх дасгалууд амжилттай гүйцэтгэгдлээ!")
print("="*60)
