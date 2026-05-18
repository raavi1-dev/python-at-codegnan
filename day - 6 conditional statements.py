# check wheather number is positive or negitive
'''
num = int(input())
if num > -1:
    print("+ve number")
else:
    print("-ve number")
'''
# check wheather the person is eligible for vote or not
'''
num = int(input())
if age > 17:
    print("eligible")
else:
    print("not eligible")
'''

# check wheather the number is even or odd
'''
number = int(input())
if number % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")
'''
# check wheather the number is divisible by 3 or not
'''
num = int(input())
if num % 3:
    print("the number is not divisible")
else:
    print(" the number is  divisible")
'''
#check the number is divisible with 3 and 5
'''
num = int(input())
if num%3==0 and num %5== 0:
    print("fizbuzz")
else:
    print(" buzz")
'''
# check wheather the number is positive, negitive, zero
'''
num  = int(input())
if num > 0:
    print("positive")
elif num < 0:
    print("negitive")
elif num == 0:
    print("zero")
'''
# check wheather the number is divisible with 3, 5, 3+5
'''
num = int(input())
if num % 3==0 and num % 5==0:
    print("fizzbuzz")
elif num % 5==0:
    print("buzz")
elif num % 3==0:
    print("fizz")
else:
    print("invalid")
'''
# check wheather the number is positive odd, positive odd and positive even, postive odd
num = int(input())
if num % 2 == 0 and num >= 0:
    print("positive even")
elif num % 2 == 1 and num >=0:
    print("positive odd")
elif num % 2==0 and num <= -1:
    print("negitive even")
elif num % 2 == 1 and num  <-1:
    print("negitive odd")
