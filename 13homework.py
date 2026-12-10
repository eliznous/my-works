#13.1
orig=(3,-2)
x,y=orig[0],orig[1]
moved=(x+2,y-1)
print('x:', x, 'y:', y)
print('Moved:', moved)
print('Original:', orig)

#13.2
giv=[("Amina",82),("Boris",57), ("Dina",91)]
ans=[]
for i in giv:
    if i[1]>=60:
        ans.append(i[0])
print(ans)

#13.3
giv=[("Amina",82),("Boris",57), ("Dina",91)]
ans=[]
record=0
for i in giv:
    if i[1]>=60 and record<i[1]:
        ans.append(i)
        record=i[1]
if len(ans)>0:
    print(ans[-1][0], ans[-1][1])
else:
    print("No records")

#13.4
visits = ["ann", "bob", "ann", "eve", "bob"]
print("visits:",len(visits))
print("people:",len(set(visits)))
print("extra repeats:",len(visits)-len(set(visits)))
print("sorted names:",sorted(set(visits)))

#13.5
python= {"ann","bob","dan"}
design= {"bob","eve"}
print("either",sorted(python|design))
print("both",sorted(python&design))
print("python only",sorted(python-design))
print("design only",sorted(design-python))
print("exactly one",sorted(python^design))

#13.6
required= {"python","git"}
entered= set("python SQL python".lower().split())
print("ready:", required<=entered)
print("missing:","".join(required-entered))
print("extra:", "".join(entered-required))

#13.7
names = ["ann", "bob", "ann", "cy", "bob"]
seen = set()
people = []
for name in names:
    if name not in seen:
        seen.add(name)
        people.append(name)
print(people)

#13.8
raw = [" Python", "SQL", "python", "", " ", " Git"]
cleaned = {s.strip().lower() for s in raw if s.strip()}
print(sorted(cleaned))
print("count:", len(cleaned))

#13.9
a = {"ann", "bob"}
b = {"bob", "cy"}
c = {"bob", "dan"}
exactly_one = (a | b | c) - ((a & b) | (a & c) | (b & c))
print("exactly one:", ",".join(sorted(exactly_one)))
print("all three:", ",".join(sorted(a & b & c)))

#13.10
registered = {'ann', 'bob', 'cy', 'dan'}
logs = [(' Python ', 'Ann'), ('python', 'BOB'),('Data', 'bob'), ('data', 'Cy'),('python', 'ann'), ('data', 'Eve')]
python= set()
data= set()

for x, y in logs:
    topic = x.strip().lower()
    person = y.strip().lower()
    if topic == 'python':
        python.add(person)
    elif topic == 'data':
        data.add(person)

all= python| data
both = python & data
exactly1 = python ^ data
absent = registered - all
unexpected = all - registered
unique = len(all)

print(f"attended: {sorted(list(all))}")
print(f"both: {sorted(list(both))}")
print(f"exactly one: {sorted(list(exactly1))}")
print(f"absent: {sorted(list(absent))}")
print(f"unexpected: {sorted(list(unexpected))}")
print(f"unique visitors: {unique}")

#Homework
#1
values = (8, 3, 8, 1, 5)
print("ends:", values[0], values[-1])
print("slice:", values[1:4])
print("count:", values.count(8))
print("index:", values.index(1))
print("tuple:", values)

#2
text = "red blue red green blue"
words = text.split()
distinct = sorted(set(words))
print("total:", len(words))
print("distinct:", len(distinct))
print("words:", distinct)

#3
guests = {"ann", "bob"}
guests.add("cy")
guests.update(["bob", "dan"])
guests.discard("eve")
guests.remove("ann")
print(sorted(guests))

#4
a = {"python", "git", "sql"}
b = {"git", "sql", "linux"}
c = {"git", "web"}
print("in all three:", sorted(a & b & c))
print("only in a",sorted(a - b - c))

#5
t1 = "python makes code clear"
t2 = "clear code helps teams"
s1 = set(t1.lower().split())
s2 = set(t2.lower().split())
shared = s1 & s2
combined = s1 | s2
score = 100.0 if len(combined)==0 else 100 * len(shared) / len(combined)
print("common:", sorted(shared))
print(f"score: {score:.1f}%")

#6
bookings = [(1,2),(1,3),(1,2),(2,1),(1,3),(1,3)]
unique = set(bookings)
repeated = {s for s in unique if bookings.count(s) > 1}
extra = len(bookings) - len(unique)
print("unique:", len(unique))
print("repeated IDs:", len(repeated))
print("extra records:", extra)

