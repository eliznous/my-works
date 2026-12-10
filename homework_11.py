#11.3
first = input("Enter the first word: ")
second = input("Enter the second word: ")
rotation = False
shift = 0
for k in range(len(first)):
    if first[k:] + first[:k] == second:
        rotation = True
        shift = k
        break
if rotation:
    print(f"Rotation! Shift by {shift}")
else:
    print("Not a rotation")

#11.4
s = input("Enter a sentence: ")
s = s.strip()
s = s[0].upper() + s[1:]
if s[-1] not in ".!?":
    s += "."
print(s)
words = s.split()
print("Words:", len(words))
vowels =0
for ch in s.lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)
position = -1
i = 1
for w in words:
    if w.lower() == "text":
        position = i
        break
    i += 1
print("Position of 'text':", position)

#11.5
s = input("Enter a sentence: ")
words = s.split()
longest = words[0]
for w in words:
    if len(w) > len(longest):
        longest = w
print(f"Longest word: {longest} (length {len(longest)})")

print("Joined:", "-".join(words))
result = ""
for w in words:
    result += w[0].upper() + w[1:] + " "
result = result.strip()
print("Capitalised:", result)

#block A
#1
word = input("enter a word")
ends = word[0] + word[-1]
middle = word[1:-1]
is_palindrome = word == word[::-1]
print(ends, "|", middle, "|", is_palindrome)

#2
text = " Hello Big World "
snake = text.strip().replace(" ", "_").lower()
print(snake)

#3
date=input("enter date")
parts = date.split(".")
formatted = "-".join([parts[2], parts[1], parts[0]])

#block B

#1
sentence = input("Enter a sentence: ")
vowels = "aeiouAEIOU"
words = sentence.split()
vowel_count = 0
for w in words:
    if w[0] in vowels:
        vowel_count += 1
print("Words starting with a vowel:", vowel_count)
reversed_sentence = " ".join(words[::-1])
print(reversed_sentence)

#2
text =input("Enter a text: ")
sub = input("Enter a substring: ")

positions = []
start = 0
while True:
    idx = text.find(sub, start)
    if idx == -1:
        break
    positions.append(idx)
    start = idx + 1

print("Positions:", positions)
print("Total:", len(positions))


