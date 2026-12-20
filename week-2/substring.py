def substring(str):
    char=set()
    left=0
    right=0
    max_len=0
    for ch in range(len(str)):
        while str[ch] in char:
               char.remove(str[left])
               left+=1


        char.add(str[ch])
        max_len=max(max_len,ch-left+1)
    return max_len

str="pwwkew"
result=substring(str)
print(result)
#print(len(result))

        