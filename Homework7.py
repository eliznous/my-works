#8.5
text = input("Enter a sentence: ")
text = text.lower()

vowels = 0
consonants = 0
digits = 0
spaces = 0

for ch in text:
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Spaces:", spaces)

#8.6
password = input("Enter a password: ")

has_upper = 0
has_digit = 0
has_symbol = 0

for ch in password:
    if ch.isupper():
        has_upper = 1
    elif ch.isdigit():
        has_digit = 1
    elif not ch.isalpha() and not ch.isdigit() and ch != " ":
        has_symbol = 1

score = has_upper + has_digit + has_symbol

if score == 3 and len(password) >= 8:
    print("strong")
elif score == 2:
    print("medium")
else:
    print("weak")

#8.7
word = input("Enter a lowercase word: ")
shift = int(input("Enter shift (1-25): "))

result = ""

for ch in word:
    if ch.isalpha():
        new_char_code = (ord(ch) - 97 + shift) % 26 + 97
        result += chr(new_char_code)
    else:
        result += ch

print(result)

#8.8
text = input("Enter text: ")

total_chars = len(text)
letters = 0
digits = 0
other = 0

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    else:
        other += 1


if total_chars > 0:
    words = text.count(" ") + 1
else:
    words = 0


longest_word = ""
current_word = ""

for ch in text:
    if ch != " ":
        current_word += ch
    else:
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""

if len(current_word) > len(longest_word):
    longest_word = current_word


print(f"Characters: {total_chars}")
print(f"Letters: {letters}  Digits: {digits}  Other: {other}")
print(f"Words: {words}")
print(f"Longest: {longest_word} ({len(longest_word)})")

for v in "aeiou":
    count = 0
    for ch in text.lower():
        if ch == v:
            count += 1
    print(f"{v}: {'*' * count}")

#Block A
#1
for i in range(1, 21):
    if i % 3 == 0:
        print("Fizz")
    else:
        print(i)
#2
n = int(input("Enter n: "))
sum_sq = 0
for i in range(1, n + 1):
    sum_sq += i * i
formula = n * (n + 1) * (2 * n + 1) // 6
print("Sum:", sum_sq, "Formula:", formula)

#3
word = input("Enter a word: ")
reversed_word = ""
for i in range(len(word) - 1, -1, -1):
    reversed_word += word[i]
print(reversed_word)

#4
sentence = input("Enter a sentence: ").lower()
letter = input("Enter a letter: ").lower()
count = 0
for ch in sentence:
    if ch == letter:
        count += 1
print("Count:", count)

#5
for i in range(4):
    print("#" * 6)

print()
for i in range(4):
    if i == 0 or i == 3:
        print("#" * 6)
    else:
        print("#" + " " * 4 + "#")

#Block B
#1
n = int(input("Enter a number n >= 2: "))
is_prime = True
for d in range(2, n):
    if n % d == 0:
        is_prime = False
        print(f"Not prime, divisor found: {d}")
        break
if is_prime:
    print("Prime")

#2
w = input("Enter a word: ").lower()
is_pal = True
for i in range(len(w) // 2):
    if w[i] != w[len(w) - 1 - i]:
        is_pal = False
        break
if is_pal:
    print("Palindrome")
else:
    print("Not a palindrome")

#3
s = input("Enter a string: ")
if len(s) > 0:
    current_char = s[0]
    count = 1
    result = ""
    for ch in s[1:]:
        if ch == current_char:
            count += 1
        else:
            result += current_char + str(count) + " "
            current_char = ch
            count = 1
    result += current_char + str(count)
    print(result)

# Block C
#1
import random
score = 0
for i in range(10):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    answer = int(input(f"What is {a} * {b}? "))
    if answer == a * b:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")
print(f"Your score: {score} out of 10")
print("Stars:", "*" * score)

#2
balance = 1000
operations = 0

pin_correct = False
for attempt in range(3):
    pin = input("PIN: ")
    if pin == "1234":
        print("Welcome!")
        pin_correct = True
        break
    else:
        tries_left = 2 - attempt
        if tries_left > 0:
            print(f"Wrong PIN, {tries_left} tries left")
        else:
            print("Card blocked")



while True:
    choice = input("> ")

    if choice == "0":
        print(f"Bye. {operations} operations, final balance {balance}")
        break

    elif choice == "1":
        print(f"Balance: {balance}")
        operations += 1

    elif choice == "2":
        amount = int(input("Amount: "))

        if amount > 500:
            print("Max 500 per withdrawal")
            continue

        if amount % 100 != 0:
            print("Multiples of 100 only")
            continue

        if amount > balance:
            print("Not enough money")
            continue

        balance -= amount
        print(f"Dispensed {amount}. Balance: {balance}")
        operations += 1

    elif choice == "3":
        amount = int(input("Amount: "))
        balance += amount
        print(f"Deposited {amount}. Balance: {balance}")
        operations += 1