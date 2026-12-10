
# 15.4
def is_valid_score(score):
    return 0 <= score <= 100

print(is_valid_score(0))
print(is_valid_score(100))
print(is_valid_score(-1))
print(is_valid_score(101))

# 15.5
def average(scores):
    if not scores:
        return None

    return sum(scores) / len(scores)

print(average([80, 100]))
print(average([]))

# 15.6

def count_words(text):
    counts = {}
    words = text.lower().split()

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts

print(count_words("Red red blue"))
print(count_words("red"))

# 15.7

def with_bonus(scores, bonus):
    result = []

    for score in scores:
        result.append(min(score + bonus, 100))

    return result
a = [80, 98]
b = with_bonus(a, 5)
print(a)
print(b)

# 15.8
def summary(scores):
    if not scores:
        return {
            'count': 0,
            'average': None,
            'highest': None
        }

    return {
        'count': len(scores),
        'average': average(scores),
        'highest': max(scores)
    }

print(summary([80, 100]))
print(summary([]))


# H1

def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

print(to_celsius(32))
print(to_celsius(212))

# H2
def count_positive(nums):
    count = 0

    for num in nums:
        if num > 0:
            count += 1

    return count

print(count_positive([-1, 0, 3, 5]))
print(count_positive([]))

# H3

def greeting(name, prefix="Hello"):
    return prefix + ", " + name + "!"

print(greeting("Mia"))
print(greeting("Leo", prefix="Welcome"))


# H4
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False

    return True

print(is_prime(2))
print(is_prime(1))
print(is_prime(9))
print(is_prime(7))

# H5
def merge_counts(a, b):
    result = a.copy()

    for word in b:
        if word in result:
            result[word] += b[word]
        else:
            result[word] = b[word]

    return result

a = {'a': 2, 'b': 1}
b = {'b': 3}

print(merge_counts(a, b))
print(a)
print(b)

# H6

def find_student(students, sid):
    if sid in students:
        return students[sid]

    return None

students = {
    's01': {'name': 'Mia', 'scores': [80, 90]}
}

student = find_student(students, 's01')

if student is not None:
    print(student['name'])
else:
    print("Unknown ID")

student = find_student(students, 's99')

if student is not None:
    print(student['name'])
else:
    print("Unknown ID")
