
# 14.1
student = {
    'name': 'Mia',
    'city': 'Kazan',
    'year': 1
}
print(student['name'])
print(student['city'])

student['city'] = 'Samara'
student['course'] = 'Python'

print(student)

# 14.2
prices = {
    'tea': 80,
    'coffee': 120,
    'juice': 100
}

name = input().strip().lower()

if name in prices:
    print(prices[name])
else:
    print('Not found')

# 14.3
stock = {
    'pen': 5,
    'book': 0,
    'bag': 3
}

total = 0
empty = []

for name, quantity in stock.items():
    print(name, quantity)
    total += quantity

    if quantity == 0:
        empty.append(name)

print('total =', total)
print('empty =', ', '.join(empty))

# 14.4
word = input()

counts = {}

for ch in word:
    if ch != ' ':
        if ch not in counts:
            counts[ch] = 0

        counts[ch] += 1

print(counts)

# 14.5
sentence = input().lower().split()

counts = {}

for word in sentence:
    if word not in counts:
        counts[word] = 0

    counts[word] += 1

if len(counts) == 0:
    print('No words')
else:
    max_word = ''
    max_count = 0

    for word, count in counts.items():
        if count > max_count:
            max_word = word
            max_count = count

    print(max_word, max_count)

# 14.6
students = {
    'Mia': {'scores': [84, 91]},
    'Leo': {'scores': [70, 80]}
}

print(students['Mia']['scores'][1])

students['Leo']['scores'].append(95)

print(students['Leo']['scores'])

# 14.7

words = input().split()

groups = {}

for word in words:
    length = len(word)

    if length not in groups:
        groups[length] = []

    groups[length].append(word)

print(groups)

# 14.8
students = {
    'Mia': [80, 100],
    'Leo': [],
    'Zoe': [70]
}

total = 0
count = 0

for name, scores in students.items():

    if len(scores) == 0:
        print(name, 'No grades')
    else:
        student_total = 0

        for score in scores:
            student_total += score
            total += score
            count += 1

        average = student_total / len(scores)

        print(name, format(average, '.1f'))

if count > 0:
    overall = total / count
    print('overall', format(overall, '.1f'))


# 14.9
students = {}

while True:
    print('1 - Add student')
    print('2 - Add grade')
    print('3 - Report')
    print('0 - Exit')

    command = input()

    if command == '1':
        sid = input('ID: ')
        name = input('Name: ')

        if sid == '' or name == '':
            print('ID and name cannot be empty')
        elif sid in students:
            print('Duplicate ID')
        else:
            students[sid] = {
                'name': name,
                'scores': []
            }
            print('Student added')

    elif command == '2':
        sid = input('ID: ')

        if sid not in students:
            print('Unknown ID')
        else:
            score = int(input('Score: '))

            if score < 0 or score > 100:
                print('Invalid score')
            else:
                students[sid]['scores'].append(score)
                print('Grade added')

    elif command == '3':
        if len(students) == 0:
            print('No students')
        else:
            for sid, record in students.items():
                scores = record['scores']

                if len(scores) == 0:
                    print(sid, record['name'], 'No grades')
                else:
                    total = 0

                    for score in scores:
                        total += score

                    average = total / len(scores)

                    print(sid, record['name'],
                          format(average, '.1f'))

    elif command == '0':
        break

    else:
        print('Unknown command')


# HOMEWORK
# 14.1
student = {
    'name': 'Mia',
    'year': 1
}

student['year'] = 2
student['city'] = 'Kazan'

print(student)

#14.2
points = {
    'Ann': 12,
    'Bob': 8,
    'Cy': 15
}

total = 0

for name, score in points.items():
    total += score

print(total)

for name, score in points.items():
    if score > 10:
        print(name)

# 14.3
words = input().lower().split()

counts = {}

for word in words:
    if word not in counts:
        counts[word] = 0

    counts[word] += 1

print(counts)

# 14.4
people = {
    'Ann': 'A',
    'Bob': 'B',
    'Cy': 'A'
}

cities = {}

for name, city in people.items():
    if city not in cities:
        cities[city] = []

    cities[city].append(name)

print(cities)

# 14.5
stock1 = {
    'a': 2,
    'b': 1
}

stock2 = {
    'b': 3,
    'c': 5
}

result = {}

for name, quantity in stock1.items():
    result[name] = quantity

for name, quantity in stock2.items():
    if name in result:
        result[name] += quantity
    else:
        result[name] = quantity

print(result)

# 14.6
students = {
    'Mia': [80, 90],
    'Leo': []
}

for name, scores in students.items():
    if len(scores) == 0:
        print(name, 'No grades')
    else:
        highest = max(scores)
        print(name, highest)
