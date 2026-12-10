#2.6
price=199.99
quantity=3
discount=0.15
print(f"Subtotal: {price*quantity:,.2f}   Discount:{((price*quantity)*discount):,.2f}   Total: {(price*quantity)-((price*quantity)*discount):,.2f}")

#2.7
a=int(input("Enter the number: "))
b=int(input("Enter another number: "))
c=(a+b)**2/(a-b) #852,457
d=(a+b**2)/(a-b) #676,767
print(f"{c:.3f}, {d:.3f}")

#2.8
from math import *
x=2.675
y=2.5
c=3.5
d=-7/2
print(f"{round(x)}, {round(x,2)}, {int(x)}, {floor(x)}, {ceil(x)}")
print(f"{round(y)}, {round(y,2)}, {int(y)},{floor(y)}, {ceil(y)}")
print(f"{round(c)}, {round(c,2)}, {int(c)}, {floor(c)}, {ceil(c)}")
print(f"{round(d)}, {round(d,2)}, {int(d)}, {floor(d)}, {ceil(d)}")

#2.9
bill=int(input("Enter the bill amount: "))
tip=int(input("Enter the tip amount: "))
people=int(input("Enter the number of people: "))

print(f"Bill amount:{bill}")
print(f"Tip (%):{tip}")
print(f"Number of people: {people}")

print(f"=== Split the Bill ===")

print(f"Tip:       {bill/100*tip:.2f}")
print(f"Total:   {bill+(bill/100*tip):,.2f}")
print(f"Each pays: {ceil((bill+(bill/100*tip))/3)}")
print(f"Change:    {((ceil((bill+(bill/100*tip))/3))*3)-(bill+(bill/100*tip)):.2f}")
print("="*23)
