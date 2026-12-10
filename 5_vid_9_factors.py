num = 15

def factors(num):
    factor = []
    for i in range(1,num+1):
        if num%i==0:
            factor.append(i)
    print(factor)

factors(num)