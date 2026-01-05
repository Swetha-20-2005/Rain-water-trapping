class Solution:
    def trap(self, height: List[int]) -> int:
        max=height[0]
        a=[]
        for i in height:
            if(max<i):
                max=i
            a.append(max)
        maxi=height[-1]
        b=[]
        for j in height[::-1]:
            if(maxi<j):
                maxi=j
            b.append(maxi)
        c=b[::-1]  
        d=[]  
        for i in range(len(a)):
            d.append(min(a[i],c[i]))
        n=[]    
        for j in range(len(height)):
            n.append(d[j]-height[j])
        sum=0
        for i in n:
            sum+=i 
        return sum    
print(Solution().trap([0,1,0,2,1,0,1,3,2,1,2,1]))               




        
