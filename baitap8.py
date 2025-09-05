# 1.Write a Python function to find the maximum of three numbers.
def ex_1(a,b,c):
    return max(a,b,c)
print(ex_1(1,2,3))


# 2.Write a Python function to sum all the numbers in a list.
def tinhtong(*args):
    s = 0
    for arg in args:
        s += arg
    return s
print(tinhtong(1,2,3))

# 3.Write a Python program to reverse a string.
def daonguocchuoi(s):
    return s[::-1]
print(daonguocchuoi("hello"))

# 4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
    if n<0:
        return "Ko tinh giai thua cho so am"
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)
print(factorial(5))
# 5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
from math import sqrt
def is_prime(numbers:int) ->bool:
    if numbers < 2:
        return False
    for i in range(2, numbers):
        if numbers % i == 0:
            return False
    return True
print(is_prime(8))

# 6.Write a Python function to print
# 1.all prime numbers that less than a number (enter prompt keyboard).
# 2.the first N prime numbers
def print_primes_under_number(n:int):
    for so in range(2, n):
        if is_prime(so):
            print(so, end=", ")
def print_n_primes(n:int):
    so = 2
    dem = 0
    while dem < 0:
        if is_prime(so):
            print(so,end=", ")
        so += 1
print_primes_under_number(20)
print_n_primes(10)

# 7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.
def lasohoanhao(n):
    tonguoc = 0
    for i in range(1,n):
        if n%i == 0:
            tonguoc += i
    return tonguoc == n
print(lasohoanhao(8))

for num in range(1, 1000):
    if lasohoanhao(num):
        print(num)



# 8.Write a Python function to check whether a string is a pangram or not.
# (Note : Pangrams are words or sentences containing every letter of the alphabet at least once. For example : "The quick brown fox jumps over the lazy dog"

def la_pangram(s):
    letters = set([ch for ch in s.lower() if ch.isalpha()])
    return len(letters) == 26

print(la_pangram("The quick brown fox jumps over the lazy dog"))
print(la_pangram("Hello world"))
