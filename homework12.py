#Block A
#1
nums = []
for i in range(5):
    nums.append(float(input(f"Enter number {i+1}: ")))

print("Smallest:", min(nums))
print("Largest :", max(nums))
print("Sum     :", sum(nums))

#2
l = [5, -45, 78, -13, 23, -9]
for i in range(len(l)):
    if l[i] < 0:
        l[i] = 0
print(l)

#3
source = [10, 20, 30, 40, 50]
reversed_list = source[::-1]
print("Source  :", source)
print("Reversed:", reversed_list)

#Block B
#1
names = ["Alice", "Bob", "Charlie", "Dan", "Eve", "Frankie", "Jo"]
long_names = [name for name in names if len(name) >= 5]
print(long_names)

#2
a = [1, 4, 9, 15]
b = [2, 3, 10, 12, 20]
merged = []
i = j = 0
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1
while i < len(a):
    merged.append(a[i])
    i += 1
while j < len(b):
    merged.append(b[j])
    j += 1
print(merged)

