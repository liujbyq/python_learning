"""
给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 满足 i != j、i != k 且 j != k ，同时还满足 nums[i] + nums[j] + nums[k] == 0 。
请你返回所有和为 0 且不重复的三元组。
注意：答案中不可以包含重复的三元组。

输入：nums = [-1,0,1,2,-1,-4]
输出：[[-1,-1,2],[-1,0,1]]
解释：
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0 。
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0 。
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0 。
不同的三元组是 [-1,0,1] 和 [-1,-1,2] 。
注意，输出的顺序和三元组的顺序并不重要。
双指针必须排序！！！！
去重的核心就是去除掉三个数中不管哪个数参与的运算
"""
def threeSum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    n=len(nums)
    res=[]
    for i in range(n):
        #这是选定三元组的第一个元素，经过排序后，如果第一个元素在前面已经处理过，则后面遇到的相同元素一定是在这个数后面
        if i>0 and nums[i]==nums[i-1]:
            continue
        #排序，只有选定的这个数大于0，在他的右边寻找另外两个数，最后的和一定会大于0，因此不需要再判断了
        if nums[i]>0:
            break
        l=i+1
        r=n-1

        while l<r:
            s=nums[i]+nums[l]+nums[r]
            if s==0:
                res.append([nums[i],nums[l],nums[r]])
                while l<r and nums[l]==nums[l+1]:#第二个数去重，对于第一第二个数确定的三元组而言，第三个数也就确定了因此需要跳过中间元素
                    l=l+1
                while l>r and nums[r]==nums[r-1]:
                    r=r-1
                l=l+1
                r=r-1
            elif s<0:
                l=l+1
            else:
                r=r-1
    return res

threeSum([-100,-70,-60,110,120,130,160])