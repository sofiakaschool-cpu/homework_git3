
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print("Output created using fibonacci sequence with input 15 is: ", fib(15))
