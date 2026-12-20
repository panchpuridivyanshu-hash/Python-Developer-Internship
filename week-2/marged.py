def marged( num1, num2):
            num3=num1+num2
            num3.sort()
            le=len(num3)
            print(le)
            if le%2==0:
                point=(num3[le//2]+num3[le//2-1])/2
                            
            else:
                point=num3[(le//2)]
            return point

num1=[1,2]
num2=[3,4]
re=marged(num1,num2)
print(re)
l1=[1,3]
l2=[2]
l3=marged(l1,l2)
print(l3)
