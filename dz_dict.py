#hw
#12
name = input()
year = int(input())
city = input()

student = {"name": name, "year": year}
student["year"] += 1
student["city"] = city

print(student)

#13
n = int(input())
revenues = {}

for _ in range(n):
    product, rev = input().split()
    revenues[product] = int(rev)

print(sum(revenues.values()))
for product, rev in revenues.items():
    if rev > 100:
        print(product)

#14
words = input().lower().split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print(freq)

#15
n = int(input())
cities = {}

for _ in range(n):
    person, city = input().split()
    cities.setdefault(city, []).append(person)

print(cities)

#16
a = {"pen": 2, "book": 1}
b = {"book": 3, "bag": 5}

c = a.copy()
for k, v in b.items():
    c[k] = c.get(k, 0) + v

print(c)
print(a)
print(b)

#17
n = int(input())
grades_dict = {}

for _ in range(n):
    parts = input().split()
    name = parts[0]
    grades = [int(x) for x in parts[1:]]
    grades_dict[name] = grades

for name, grades in grades_dict.items():
    if grades:
        print(name, max(grades))
    else:
        print(name, "No grades")