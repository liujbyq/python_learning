def longestConsecutive(nums: list[int]) -> int:
    nums=sorted(set(nums))
    i=0
    sum1=1
    longest=0
    print(nums)
    for i in range(0,len(nums)-1):
        if nums[i]+1==nums[i+1]:
            sum1=sum1+1
        else:
            longest=max(longest,sum1)
            print(longest)
            sum1=1
    return max(longest,sum1)
print(longestConsecutive([0,3,7,2,5,8,4,6,0,1]))