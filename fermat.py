# Dakota DeAnda
# CS 4412 - 01
# Project 1
import random


def prime_test(N, k):
	# This is main function, that is connected to the Test button. You don't need to touch it.
	return fermat(N,k), miller_rabin(N,k)


def mod_exp(x, y, N):
    # Modular exponentiation function based the book example and parts of online examples
    # O(n) when ignoring constant calls
    output = 1
    x = x % N
    while (y > 0):
        if (y & 1): output = (output * x) % N
        y = y >> 1
        x = (x * x) % N
    return output
	

def fprobability(k):
    # Finds the probability for Fermats Theorem based on input k (based off book function)
    # O(1) constant time since it only needs to execute once per call
    return 1 - (1 / (pow(2,k)))


def mprobability(k):
    # Finds the probability for the Miller-Rabin test based on input k (based off example on webpage)
    # O(1) constant time since it only needs to execute once per call
    return 1 - (1 / (pow(4, k)))


def fermat(N,k):
    # Algorithm for Fermats Theorem, check for corner cases first
    # Takes O(k*(n)) where k is input for amount of times to run
    if (N == 2 or N == 3): return 'prime'
    elif (N == 1 or N == 4): return 'composite'

    for x in range(k):
        a = random.randint(2, N-2)
        if (mod_exp(a, N-1, N) != 1): return 'composite'
    return 'prime'


def miller_rabin(N,k):
    # Algorithm for the Miller-Rabin test, check for corner cases first
    # Takes O(k*n^2)
    if (N == 2 or N == 3): return 'prime'
    elif (N % 2 == 0): return 'composite'

    a = 0
    b = N - 1
    while b % 2 == 0:
        a += 1
        b //= 2
    for i in range (k):
        c = random.randint(2, N - 1)
        d = mod_exp(c, b, N)
        if (d == 1 or d == N - 1): continue
        for i in range (a - 1):
            d = mod_exp(d, 2, N)
            if (d == N - 1): break
        else: return 'composite'
    return 'prime'
