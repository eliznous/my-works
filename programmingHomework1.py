#task1.6
name=input("Your name:")
age=int(input("Your age:"))
print(f"{name}, you are {age} years old. In 10 years, you will be {age + 10} years old.")

#task1.7
number1=float(input("Please, enter a number"))
number2=float(input("Please, enter another number"))
print(f"sum:{number1+number2}")
print(f"difference: {abs(number1-number2)}")
print(f"product:{number1*number2}")
print(f"quotient:{number1/number2}")

#task1.8
c=float(input(f"Temperature in °C:"))
f=float(c*(9/5)+32)
print(f"{c}°C = {f}°F")

#task1.9
name=input("Please, enter your Name:")
prof=input("Please, enter your Profession:")
city=input("Please, enter your City:")
print("=== Business Card ===")
print(f"Name: {name}")
print(f"Profession: {prof}")
print(f"City: {city}")
print("====================")


