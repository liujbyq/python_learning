"""给定一个字符串 s ，请你找出其中不含有重复字符的 最长 子串 的长度。
输入: s = "abcabcbb"
输出: 3 
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。注意 "bca" 和 "cab" 也是正确答案。
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。

"""


def lengthOfLongestSubstring(s: str) -> int:
        n=len(s)
        last={}
        ans=0
        back=0
        for front in range(n):
                ch=s[front]
                if ch in last and last[ch]>=back:
                        back=last[ch]+1
                last[ch]=front
                ans=max(ans,front-back+1)
        return ans
lengthOfLongestSubstring("abcabcbb")