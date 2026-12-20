#List me largest number find karo.
list=[23,45,23,44,32,3,76,54,43,23,45]
larg=list[0]
for i in range(1,len(list)):
    
    if list[i]>larg:
        larg=list[i]
print(larg)
print(max(list))
#List me smallest number find karo.
print(min(list))
#List ke sabhi numbers ka sum nikalo.
print(sum(list))
#List me even numbers print karo.
print("even:",end='')
for i in range(1,len(list)):
    if list[i]%2==0:
        print(list[i])
print("odd:",end='')
for i in range(1,len(list)):
    if list[i]%2!=0:
        print(list[i])
