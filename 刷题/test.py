"""import operator
def groupAnagrams(strs: list[str]) -> list[list[str]]:
    estrs=[]
    total=[]
    num1=0
    num2=0
    current=[]
    response=[]
    visit=[]
    for i in range(0,len(strs)):
        visit.append(0)
    for estr in strs:
        for i in range(0,len(estr)):
            estrs.append(estr[i])
        estrs.sort()
        total.append(estrs)
        estrs=[]
    print(total)
    for astr in total:
        if visit[num1]==0:
            current.append(strs[num1])
        for bstr in total[num1+1:]:
            num2+=1
            if operator.eq(astr,bstr) and visit[num2]==0 and visit[num1]==0:
                visit[num2]=1
                current.append(strs[num2])
        num1+=1
        num2=num1
        if len(current)!=0:
            response.append(current)
        current=[]
groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])"""


import collections
def groupAnagrams(strs: list[str]) -> list[list[str]]:
    mp=collections.defaultdict(list)
    for i in strs:
        key="".join(sorted(i))
        mp[key].append(i)
    return list(mp.values())
groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        
