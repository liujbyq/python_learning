"""给定两个字符串 s 和 p，找到 s 中所有 p 的 异位词 的子串，返回这些子串的起始索引。不考虑答案输出的顺序。
#*示例 1:
输入: s = "cbaebabacd", p = "abc"
输出: [0,6]
解释:
起始索引等于 0 的子串是 "cba", 它是 "abc" 的异位词。
起始索引等于 6 的子串是 "bac", 它是 "abc" 的异位词。
#*示例 2:
输入: s = "abab", p = "ab"
输出: [0,1,2]
解释:
起始索引等于 0 的子串是 "ab", 它是 "ab" 的异位词。
起始索引等于 1 的子串是 "ba", 它是 "ab" 的异位词。
起始索引等于 2 的子串是 "ab", 它是 "ab" 的异位词。
"""
"""#!暴力解法
def findAnagrams(s: str, p: str) -> list[int]:
    n_s=len(s)
    n_p=len(p)
    target={}
    cur={}
    result=[]
    for st in p:
        if st in target:
            target[st]+=1
        else:
            target[st]=1
    for i in range(n_s-n_p+1):
        for j in range(n_p):
            cur[s[i+j]]=0
        for j in range(n_p):
            if s[i+j] in target:
                cur[s[i+j]]+=1
        if target==cur:
            result.append(i)
        cur.clear()
    return result
findAnagrams("cbaebabacd","abc")
"""


from collections import Counter
def findAnagrams(s: str, p: str) -> list[int]:
    n_s=len(s)
    n_p=len(p)
    target={}
    cur={}
    result=[]
    for st in p:
        if st in target:
            target[st]+=1
        else:
            target[st]=1
    for i in range(n_s-n_p+1):
        cur=Counter(s[i:i+n_p])
        if cur==target:
            result.append(i)
    return result


print(findAnagrams("cbaebabacd","abc"))





