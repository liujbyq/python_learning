def removeElement(nums:list[int],val:int)->int:
    quick , slow =0,0
    while(quick<len(nums)):
        if nums[quick]!=val:
            nums[slow]=nums[quick]
            slow+=1
        quick+=1
    return slow