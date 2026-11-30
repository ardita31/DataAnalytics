## Ex.2D Lambdas and generators
## Lab 1 

n = [8, -4, 'banana']
doubler = lambda n: n*2
print([doubler(x) for x in n])

tripler = lambda n: n*3 
print([tripler(x) for x in n])

factors = [4, 5, 6, 7, 8, 9, 10]
multiplier = lambda n, m: n * m 
for m in factors:
    print([multiplier(x, m)for x in n])