nums = [5,-2,3,9,0,6,10,7]

def fun(nums):
    temp = nums[-1]
    for i in range((len(nums)-2),-1,-1): #so the loop will run from second last index to 0th index
        nums[i+1] = nums[i]
    nums[0] = temp
    print(nums)

fun(nums)