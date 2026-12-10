#9.7
n = int(input("Enter a whole number n >= 2: "))
found = 0
for d in range(2, n):
    if n % d == 0:
        found = d
        break

if found == 0:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime - divisible by {found}")

#9.8
N = int(input("Enter N: "))
count = 0

for num in range(2, N + 1):
    is_prime = True
    for d in range(2, num):
        if num % d == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
        count += 1

print(f"Total primes: {count}")

#9.9
n = int(input("Enter a number: "))
original_n = n
d = 2
factors = []

while n > 1:
    while n % d == 0:
        factors.append(d)
        n = n // d
    d += 1
a=''
for i in range(0, len(factors)):
    a+=str(factors[i])
    a+=" "
print(f"{original_n} -> {a}")

#9.10
import random

target = random.randint(1, 100)
tries = 0
won = False

while tries < 7:
    guess = int(input("Guess: "))
    if guess < 1 or guess > 100:
        print("Out of range. Try again.")
        continue
    tries += 1
    if guess < target:
        print("higher")
    elif guess > target:
        print("lower")
    else:
        print(f"correct in {tries} tries")
        won = True
        break

if not won:
    print(f"You lost, it was {target}")

#9.11
low, high = 1, 100
tries = 0

while low <= high:
    guess = (low + high) // 2
    tries += 1
    ans = input(f"Is it {guess}? (h/l/y) ").lower()
    if ans == 'h':
        low = guess + 1
    elif ans == 'l':
        high = guess - 1
    elif ans == 'y':
        print(f"Got it in {tries} tries")
        break
else:
    print("Player cheated")

# 9.12
import random

best = 8

while True:
    target = random.randint(1, 100)
    tries = 0
    won = False

    while tries < 7:
        guess = int(input("Guess: "))
        if guess < 1 or guess > 100:
            print("Out of range. Try again.")
            continue
        tries += 1
        if guess < target:
            print("higher")
        elif guess > target:
            print("lower")
        else:
            print(f"correct in {tries} tries")
            won = True
            break

    if won:
        if tries < best:
            best = tries
    else:
        print(f"You lost, it was {target}")

    play_again = input("Play again? (y/n) ").lower()
    if play_again == 'n':
        break

print(f"Best: {best} tries")

# Block A
#1
print("  ", end="")
for i in range(1, 6):
    print(f"{i:3}", end="")
print()
for i in range(1, 6):
    print(f"{i} ", end="")
    for j in range(1, 6):
        print(f"{i+j:3}", end="")
    print()

# 2
k = int(input("Enter k: "))
for i in range(1, k + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

#3
while True:
    n = int(input("Enter n (0 to infinity): "))
    if n == 0:
        break
    found = 0
    for d in range(2, n):
        if n % d == 0:
            found = d
            break
    if found == 0:
        print(f"{n} is prime")
    else:
        print(f"{n} is not prime - divisible by {found}")

# Block B
# 1
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True

for p in range(2, 99):
    if is_prime(p) and is_prime(p + 2):
        print(f"({p}, {p + 2})")


# 2
k = int(input("Enter k: "))
for i in range(1, k + 1):
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()

# Block C
# 1
import random

drawn = []
while len(drawn) < 3:
    num = random.randint(1, 10)
    if num not in drawn:
        drawn.append(num)

print("Guess 3 numbers between 1 and 10:")
guesses = []
for i in range(3):
    g = int(input(f"Guess {i+1}: "))
    guesses.append(g)

matches = sum(1 for g in guesses if g in drawn)
print(f"Drawn numbers: {drawn}")
print(f"Your guesses: {guesses}")
print(f"Matched: {matches}")

#2
secret = "python"
guessed = []

while True:
    display = ""
    for ch in secret:
        if ch in guessed:
            display += ch + " "
        else:
            display += "_ "
    print(display.strip())

    if all(ch in guessed for ch in secret):
        print("You won!")
        break

    letter = input("Guess a letter: ").lower()
    if letter in guessed:
        print("Already guessed.")
    else:
        guessed.append(letter)
        if letter not in secret:
            print("Wrong!")


