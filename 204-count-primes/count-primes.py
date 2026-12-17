class Solution:
    def countPrimes(self, n: int) -> int:
        num = [1] * n
        
        if n == 0 or n == 1:
            return 0

        num[0] , num[1] = 0 , 0
        for i in range(2 ,n):
            if num[i] == 1 :
                for j in range(i+i , n ,i):
                    num[j] = 0
        return sum(num)




    
        