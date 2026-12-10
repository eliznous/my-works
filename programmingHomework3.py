#3.6
year=int(input("Enter a year:"))
print((year%4==0 and year%100!=0) or (year%400==0))

#3.7
age=int(input("Enter your age:"))
ans=input("Are you a student? ")
print(f"Student:{ans},Discount:{(age<18)or(age>65)or (ans=="yes")}")

#3.8
numbers = ["42", "3.7", "0", ""]

for s in numbers:
    print(s)
    # int()
    try:
        print("int():  ", int(s))
    except ValueError as error:
        print(f"int(): Crash: {error}")

    # float()
    try:
        print("float():", float(s))
    except ValueError as error:
        print(f"float(): Crash: {error}")

    # bool()
    # bool() of a string never crashes
    print("bool(): ", bool(s))

#3.9
age=int(input("please, enter your age"))
id=input("Do you have an ID (yes/no):")
member=input("Are you a member (yes/no):")
money=int(input("How much money do you have:"))
print(f"Age: {age}")
print(f"Has ID? (yes/no): {id}")
print(f"Member? (yes/no): {member}")
print(f"Money: {money}")
print("=== Door report ===")
print(f"Can enter: {age>=18 and id=="yes"}")
print(f"Free entry: {member=="yes" and age<25}")
print(f"Can buy drink: {(age>=18 and id=="yes") and money>=10}")
print(f"VIP: {age>30 and money>=100}")

#Block B
#1
password=input("Enter the password: ")
print(f"Good password: {len(password)>=8 and password!="password"}")

#2
#a,b,c - sides of the triangle
a=int(input("Enter the length of a:"))
b=int(input("Enter the length of b:"))
c=int(input("Enter the length of c:"))
print(f"a,b and c can form a triangle: {a<b+c and b<a+c and c<a+b}")

#3
t=int(input("The temperature in degrees Celsius:"))
rain=input("Is it gonna be raining?(yes/no): ")
print(f"Good for picnic: {20<=t<=30 and rain=="no"}")
print(f"Good for cinema: {not(20<=t<=30 and rain=="no")}")



