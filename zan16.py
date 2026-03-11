from sys import*
import sys
sys.setrecursionlimit(10**4)
sys.set_int_max_str_digits(0)
def F(n):
    if n<20:
        return n
    elif n>=20:
        return (n-6)*F(n-7)
print (int(F(47872)-290*F(47865)) / F(47858))