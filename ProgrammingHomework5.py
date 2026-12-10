#5.6
n = int(input("Please enter a number: "))

print("positive" if n > 0 else "not positive")
print(n if n >= 0 else -n)
print("1 file" if n == 1 else f"{n} files")

#5.7
age = int(input("Enter your age: "))
day_type = input("Is it weekday/weekend: ").lower()
is_student = input("Are you a student? (yes/no): ").lower()

if age < 6:
    price = 0
elif day_type == "weekend":
    price = 500
else:
    if is_student == "yes":
        price = 250
    else:
        price = 350

print(price)

#5.8
a = float(input("Enter the side a: "))
b = float(input("Enter the side b: "))
c = float(input("Enter the side c: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Not a triangle")

#5.9
a = float(input("a: "))
op = input("op: ")
b = float(input("b: "))

result = None

if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "/":
    if b == 0:
        print("Cannot divide by zero")
    else:
        result = a / b
elif op == "//":
    if b == 0:
        print("Cannot divide by zero")
    else:
        result = a // b
elif op == "%":
    if b == 0:
        print("Cannot divide by zero")
    else:
        result = a % b
elif op == "**":
    result = a ** b
else:
    print(f"Unknown operator: {op}")

if result is not None:
    final_result = int(result) if result == int(result) else result
    print(f"{a:.1f} {op} {b:.1f} = {final_result}")

#1
num = float(input("Enter a number: "))
if num > 0:
    print("positive")
elif num < 0:
    print("negative")
else:
    print("zero")

# 2.
temp = float(input("Enter temperature: "))
if temp < 0:
    print("coat")
elif 0 <= temp <= 15:
    print("jacket")
elif 16 <= temp <= 25:
    print("t-shirt")
else:
    print("stay in the shade")
#3
day = int(input("Enter day number (1-7): "))
if day == 1: print("Monday")
elif day == 2: print("Tuesday")
elif day == 3: print("Wednesday")
elif day == 4: print("Thursday")
elif day == 5: print("Friday")
elif day == 6: print("Saturday")
elif day == 7: print("Sunday")
else: print("Invalid day")
# 4.
print("\nTask A4:")
word1 = input("Enter the first word: ")
word2 = input("Enter the  second word: ")
if len(word1) > len(word2):
    print(word1)
elif len(word2) > len(word1):
    print(word2)
else:
    print("same length")

# 5.

n = int(input("Enter a number: "))
print("Even" if n % 2 == 0 else "Odd")

age=int(input("please, enter your age"))
print("Sorry,18+ only" if age >= 18 else "Show your ID please")

val = float(input("Enter value: "))
print("Positive" if val > 0 else "Not positive")


#6
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (m): "))
bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"

print(f"BMI: {bmi:.2f} - Category: {category}")

#7
kwh = float(input("Enter kWh used: "))
if kwh <= 100:
    total = kwh * 5.0
elif kwh <= 300:
    total = (100 * 5.0) + ((kwh - 100) * 6.5)
else:
    total = (100 * 5.0) + (200 * 6.5) + ((kwh - 300) * 8.0)

print(f"Total cost: {total:.2f}")

#8
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

if a == 0:
    print("Not a quadratic equation (a cannot be 0)")
else:
    D = b ** 2 - 4 * a * c
    if D > 0:
        x1 = (-b + D**0.5) / (2 * a)
        x2 = (-b - D**0.5) / (2 * a)
        print(f"Two roots: x1 = {x1}, x2 = {x2}")
    elif D == 0:
        x = -b / (2 * a)
        print(f"One root: x = {x}")
    else:
        print("no real roots")


# 9
age = int(input("Enter age: "))
has_id = input("Do you have an ID? (yes/no): ")
has_membership = input("Do you have a membership? (yes/no): ")
money = float(input("How much money do you have? "))

if age < 18:
    print("Rejected: Too young")
elif  has_id=="no":
    print("Rejected: ID is required")
elif has_membership=="yes" and money >= 10:
    print("Access granted: VIP entry (Discount applied)")
elif has_membership=="yes" and money < 10:
    print("Access granted: Member, but low balance")
elif has_membership=="no" and money >= 20:
    print("Access granted: Standard entry")
else:
    print("Rejected: Insufficient funds and no membership")

# 2.
print("Options: rock, paper, scissors")
p1 = input("Player 1, enter your move: ")
p2 = input("Player 2, enter your move: ")

right_moves = ["rock", "paper", "scissors"]

if p1 not in right_moves or p2 not in right_moves:
    print("Invalid move! Please enter rock, paper, or scissors.")
elif p1 == p2:
    print("Draw")
elif (p1 == "rock" and p2 == "scissors") or \
     (p1 == "scissors" and p2 == "paper") or \
     (p1 == "paper" and p2 == "rock"):
    print("Player 1 wins!")
else:
    print("Player 2 wins!")