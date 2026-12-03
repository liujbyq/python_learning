#[left,right]
def search(nums:list[int],k:int):
    left=0
    right=len(nums)-1
    while(left<=right):
        mid=(right+left)//2
        """
        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6 
             |     |     |
            left  mid  right

        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6 
                     | | |
                   left|right
                      mid
        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6  
                       | |
                       |right
                     left(mid)                    
        """
        if nums[mid] == k:
            return mid
        elif nums[mid] < k:
            left=mid+1
        else:
            right=mid-1
#[left,right)
def search1(nums:list[int],k:int):
    left=0
    right=len(nums)+1
    while(left<right):#左闭右开的意思是如果最后区间为【4，5）取4，如果为【4，4）说明没有找到，跳出循环
        mid=(right+left)//2
        """        
        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6 越界（意味着右侧取不到）
             |     |        |
            left  mid     right
        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6 越界
             | |   |
           left| right
              mid
        数组：1 2 3 4 5 6 7
        下标：0 1 2 3 4 5 6 越界
             | | 
      (mid)left|
            right
            [left,right)
            [0,1)
            取nums[0]比较
        """
        if nums[mid]==k:
            return mid
        elif nums[mid]>k:
            right=mid
        else:
            left=mid+1
