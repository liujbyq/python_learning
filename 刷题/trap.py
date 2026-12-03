"""给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
输出：6
解释：上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。 
"""

"""
#!动态规划思想
def trap(height: list[int]) -> int:
    max_left=0
    max_right=0
    max_right_s=[]
    max_left_s=[]
    #*数组记最大值
    for i in range(len(height)):
        max_left=max(max_left,height[i])
        max_left_s.append(max_left)
    for i in range(-1,-len(height)-1,-1):
        max_right=max(max_right,height[i])
        max_right_s.append(max_right)
    max_right_s.reverse()#反转数组
    sum=0
    for i in range(0,len(height)):
        sum=min(max_right_s[i],max_left_s[i])-height[i]+sum
    return sum
print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))
"""
#!双指针
def trap(height: list[int]) -> int:
    left_max,right_max=0,0
    left,right=0,len(height)-1
    sum=0
    while left<right:
        left_max=max(left_max,height[left])#*维护的是从左向右遍历过程中的最大值，和当前left指针所指向的元素的大小
        right_max=max(right_max,height[right])#*对称的右侧的
        if left_max<=height[right]:#*左侧最高的是较小的一方，根据 min（left，right）-height【i】公式，只需要知道谁是较小的一方就可以得到结果
            sum=sum+left_max-height[left]
            left=left+1
        if right_max<height[left]:
            sum=right_max+sum-height[right]
            right=right-1
    return sum
print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))