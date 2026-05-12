n =10
fib_series = lambda n: [0,1] if n==2 else fib_series(n-1) + [fib_series(n-1)[-1]+fib_series(n-1)[-2]]
print(fib_series(n))