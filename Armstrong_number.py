num = int(input("Enter a number:"))
sum = 0
for digit in str(num):
    sum += int(digit) ** len(str(num))

if sum == num:
    print(num, "is an Armstrong number.")
else:
    print(num, "is not an Armstrong number.")