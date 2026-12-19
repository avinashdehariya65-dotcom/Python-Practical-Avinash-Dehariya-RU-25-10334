#Check Prime Number and Armstrong Number
n = int(input("Enter a number: "))

# Prime check
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime")

# Armstrong check
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong")