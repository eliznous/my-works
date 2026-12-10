#homework
#12
n=int(input("enter a number:"))
s1=input("enter numbers:").split()
s=tuple(map(int,s1))
isk=int(input("enter a number:"))
print("Ends:",s[0],s[-1])
print("Middle:",s[1:-1])
print("Count:",s.count(isk))
print("First index:",s.index(isk) if isk in s else -1)
print("Original:", s1)

#13
n=int(input("enter a number:"))
stud=[]
m=0
for i in range(n):
    parts=input("enter name and score").split()
    if int(parts[1])>m:
        m=int(parts[1])
    stud.append((parts[0],int(parts[1])))
ans=[i[0] for i in stud if i[1]==m]
print("Top score:",m)
print("Top students:",ans)

#14
names = set(input().split())
n = int(input())
for i in range(n):
    command, name = input().split()
    if command == "ADD":
        names.add(name)
    elif command == "DISCARD":
        names.discard(name)
    elif command == "REMOVE":
        names.remove(name)
    elif command == "HAS":
        print("HAS green:",name in names)

print(sorted(names))

#15
line1 = input()
line2 = input()
words1 = set(line1.lower().split())
words2 = set(line2.lower().split())
common = words1 & words2
union = words1 | words2
if len(union) == 0:
    percent = 100.0
else:
    percent = 100 * len(common) / len(union)
print("Common:",sorted(common))
print("Overlap:",f"{percent:.1f}%")

#16
A = set(input().split())
B = set(input().split())
C = set(input().split())
common_all = A & B & C
only_a = A - B - C
print("All three:", sorted(common_all))
print("Only A:", sorted(only_a))

#17
n = int(input())
routes = set()
duplicates = 0
for i in range(n):
    a, b = input().split()
    route = (a, b) if a < b else (b, a)
    if route in routes:
        duplicates += 1
    else:
        routes.add(route)
print("Routes:",sorted(routes))
print("Duplicates:", duplicates)
