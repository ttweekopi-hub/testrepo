def fibo(n):
    a, b = 0, 1
    for _ in range(n):
        print(a)
        temp = b #save old b value
        b = a + b #update b value
        a = temp #update a value
        
fibo(6)

