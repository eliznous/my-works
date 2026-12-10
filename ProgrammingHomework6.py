#7.5
attempts = 0
while True:
    attempts += 1
    age = int(input("Age: "))
    if 0 <= age <= 120:
        print(f"Valid age: {age}")
        break
    elif attempts >= 3:
        print("Giving up")
        break
    else:
        print("Try again")

#7.6
total = 0

while True:
    print("1 — add a number to a total")
    print("2 — show the total")
    print("3 — reset")
    print("0 — exit")

    choice = input("Choose an option: ")

    if choice == '1':
            n = float(input("Enter a number: "))
            total += n
    elif choice == '2':
        print(f"Current total: {total}")
    elif choice == '3':
        total = 0
        print("Total reset.")
    elif choice == '0':
        break
    else:
        print("Unknown option")

#7.7
import random

secret = random.randint(1, 100)
tries = 0

print("I'm thinking of a number between 1 and 100.")

while True:
    guess = int(input("Your guess: "))
    if guess < 1 or guess > 100:
        print("Out of range! Please guess between 1 and 100.")
        continue
    tries += 1

    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        print(f"Correct! You guessed it in {tries} tries.")
        break

#7.8
balance = 1000
pin_attempts = 0
operations_count = 0

print("--- ATM LOGIN ---")
while pin_attempts < 3:
    pin = int(input("PIN: "))

    if pin == 1234:
        print("Welcome!")
        break
    else:
        pin_attempts += 1
        if pin_attempts < 3:
            print(f"Wrong PIN, {3 - pin_attempts} tries left")


if pin_attempts == 3:
    print("Card blocked")


else:
    while True:
        print("1 — balance, 2 — withdraw, 3 — deposit, 0 — exit")
        choice = int(input(">"))

        if choice == 0:
            break

        elif choice == 1:
            print(f"Balance: {balance}")

        elif choice == 2:
            amount = int(input("Amount: "))

            if amount > 500:
                print("Max 500 per withdrawal")
            elif amount > balance:
                print("Not more than the balance")
            elif amount % 100 != 0:
                print("Multiples of 100 only")
            else:
                balance -= amount
                operations_count += 1
                print(f"Dispensed {amount}. Balance: {balance}")

        elif choice == 3:
            amount = int(input("Amount: "))
            balance += amount
            operations_count += 1
            print(f"Deposited {amount}. Balance: {balance}")

    print(f"Bye. {operations_count} operations, final balance {balance}")

#block A
# 1.
i=2
while i<51:
    print(i, end="")
    i+=2


# 2.

n = int(input("Enter n: "))
if n < 0:
    print("Factorial not defined for negative numbers.")
else:
    fact = 1
    i=1
    while i<=n:
        fact *= i
        i+=1
    print(f"{n}! = {fact}")


# 3.

num = int(input("Enter a whole number: "))
reversed_num = 0
temp = abs(num)
while temp > 0:
    digit = temp % 10
    reversed_num = reversed_num * 10 + digit
    temp //= 10

if num < 0:
    reversed_num = -reversed_num
print(f"Reversed: {reversed_num}")


# 4.
count_squares = 0
i = 1
while i * i < 500:
    print(i * i, end=" ")
    count_squares += 1
    i += 1
print(f"\nTotal count: {count_squares}")

# 5.
count_nums = 0
largest = None
while True:
    val = float(input("Enter a number (negative to stop): "))
    if val < 0:
        break
    count_nums += 1
    if largest is None or val > largest:
        largest = val
print(f"Count: {count_nums}, Largest: {largest}")

#Block B
# 1.
monthly_deposit = float(input("Monthly deposit: "))
annual_interest = float(input("Annual interest %: "))
target = float(input("Target amount: "))

balance = 0
months = 0
monthly_rate = (annual_interest / 100) / 12

while balance < target:
    balance += monthly_deposit
    balance += balance * monthly_rate
    months += 1

print(f"Months needed: {months}")
print(f"Final balance: {balance:.2f}")


# 2. Collatz sequence

n = int(input("Enter starting n: "))
steps = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
print(f"Steps taken: {steps}")


# 3. Password gate
stored_password = "Secure123"
attempts = 0
authenticated = False

while attempts < 5:
    pwd = input("Enter password: ")
    if pwd == stored_password:
        authenticated = True
        print("Access granted.")
        break
    else:
        attempts += 1
        print(f"Incorrect. {5 - attempts} attempts left.")

if not authenticated:
    print("Locked out.")


# BLOCK C
print("--- Vending Machine ---")
money = 0.0

while True:
    print("Menu:")
    print("1. Water - $1.00")
    print("2. Chips - $2.50")
    print("3. Candy - $3.00")
    print("4. Insert Money")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == '0':
        if money > 0:
            print("Returning change: $", money)
        print("Goodbye!")
        break

    elif choice == '4':
        amount = float(input("Insert amount: "))
        money = money + amount
        print("Total money: $", money)

    elif choice == '1':
        if money >= 1.00:
            money = money - 1.00
            print("Dispensed Water. Remaining: $", money)
        else:
            print("Not enough money.")

    elif choice == '2':
        if money >= 2.50:
            money = money - 2.50
            print("Dispensed Chips. Remaining: $", money)
        else:
            print("Not enough money.")

    elif choice == '3':
        if money >= 3.00:
            money = money - 3.00
            print("Dispensed Candy. Remaining: $", money)
        else:
            print("Not enough money.")

    else:
        print("Unknown option.")


# 2

#"Bug 1: Missing increment"
# i = 0
# while i < 5:
#     print(i)   # i never changes, so this runs forever!
#     # Missing: i = i + 1

# FIX:
i = 0
while i < 5:
    print(i)
    i = i + 1

#"Bug 2: Wrong direction"
# x = 10
# while x > 0:
#     print(x)   # x gets smaller, but never reaches 0? No, it starts at 10 and never changes.
#     # Missing: x = x - 1

#FIX
x = 10
while x > 0:
    print(x)
    x = x - 1

#"Bug 3: Infinite while True"
# while True:
#     print("Stuck")  # There is no break statement, so it never stops.

# FIX:
count = 0
while True:
    print("Stuck")
    count = count + 1
    if count == 1:  # Stop after one loop
        break

#"Bug 4: Step after continue
# n = 0
# while n < 5:
#     print(n)
#     if n<10:continue  it makes no sense
#     n+=1

# FIX:
n = 0