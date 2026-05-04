def isPowerOf8(num):
    if num <= 0:
        return False
    while num % 8 == 0:
        num = num // 8
    return num == 1

number = int(input("Enter your number : "))
if isPowerOf8(number):
    print(number, "is the power of 8.🥳🥳🥳")
else:
    print(number, "is not the power of 8.😭😭😭")