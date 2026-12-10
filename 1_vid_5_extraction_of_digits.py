n = 5873
digits = []
while n>0:
    a = n%10
    print(a)
    digits.append(a)
    n=n//10
    print(digits)
print(len(digits))