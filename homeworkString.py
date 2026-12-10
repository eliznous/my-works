# Task 12
s = input()
k = int(input())
print(s[k:] + s[:k])

# Task 13
email = input()
at = email.find('@')
print(email[:at])
print(email[at+1:])

# Task 14
path = input("Enter file path: ")
filename = path.split('/')[-1]
parts = filename.split('.')
name = '.'.join(parts[:-1])
extension = parts[-1]
print("File name:", name)
print("Extension:", extension)

# Task 15
s = input()
c = input()
print(s.replace(c, ''))

# Task 16
s = input()
part = input()
count = 0
start = 0
while True:
    idx = s.find(part, start)
    if idx == -1:
        break
    count += 1
    start = idx + 1
print(count)

# Task 17
line = input()
items = line.split(';')
result = []
for item in items:
    item = item.strip()
    if item != '':
        result.append(item)
result.reverse()
print(' / '.join(result))
