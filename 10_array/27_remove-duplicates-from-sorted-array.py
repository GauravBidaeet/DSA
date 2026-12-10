arr = [1,1,1,2,3,4,4,7,9,9,9,10]
l = len(arr)
frequeuncy = {}

def remove_duplicates(arr,frequency):
    to_remove = []
    for i in range(l):
        if arr[i] in frequeuncy:
            to_remove.append(arr[i])
        else:
            frequeuncy[arr[i]] = 1
    while len(to_remove) != 0:
        arr.remove(to_remove[0])
        to_remove.pop(0)
        arr.append(0)
    print(arr)

remove_duplicates(arr,frequeuncy)
  



    



    