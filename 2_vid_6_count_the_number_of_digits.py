#count number of digits

n = 5873
count = 0
while n>0:
    digit = n%10
    print(digit)
    n = n//10
    count +=1
    print('count : ',count)
