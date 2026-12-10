# eg. 153 = 1^3 + 5^3 + 3^3 = 1+125+27 = 153
# eg. 1634 = 1^4 + 6^4 + 3^4 + 4^4 = 1+1296+81+256 = 1634

n = 1634
num = n
m = str(num)
length = len(m)
digits = 0
while num>0:
    a = num%10
    b = a**length
    digits = digits + b
    num = num//10

if n == digits:
    print("armstrong")
else:
    print("its not")
