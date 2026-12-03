"""
给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。
子数组是数组中元素的连续非空序列。
示例 1：
输入：nums = [1,1,1], k = 2
输出：2
示例 2：
输入：nums = [1,2,3], k = 3
输出：2
"""
def subarraySum(nums: list[int], k: int) -> int:
    presum=[]
    hashlib={}
    ans=0
    for i in range(len(nums)):
        presum.append(0)
    presum[0]=nums[0]
    hashlib[0]=0
    for i in range(1,len(nums)):
        presum[i]=presum[i-1]+nums[i]
        hashlib[presum[i]]=i
    for i in range(len(presum)):
        target=k-presum[i]
        if target in hashlib:
            ans=ans+1
    return ans

    
print(subarraySum([1,2,3],3))
