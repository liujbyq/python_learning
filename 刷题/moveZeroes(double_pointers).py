def moveZeroes(nums: list[int]) -> None:
    l=0
    r=0
    while(r<len(nums)):
        if nums[r]!=0:
            nums[r],nums[l]= nums[l],nums[r]
            l=l+1
        r=r+1
    print(nums)
moveZeroes([0,1,0,3,12])    