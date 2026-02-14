
# =====================================
# Program Name : Armstrong_Number_Code
# Description  : Program to Check Armstrong number 
# Author       : Vanshuu
# Date         : 14-02-2026
# =====================================


num = int(input("Enter a number: "))
n = num
power =len(str(n))
total = 0

while n > 0:
    digit = n%10
    total += digit**power
    n = n//10

if total == num:
    print(num,": Is an Armstrong number: ")
else:
    print(num,": Is Not an Armstrong number")
