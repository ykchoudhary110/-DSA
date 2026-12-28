class Solution:

    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n
        dp= [0]*(n+1)
        dp[1]=1
        dp[2]=2
        for i in range(3, n+1):
            dp[i]= dp[i-1]+dp[i-2]
        return dp[n]
       

#dp[i]

#i incresees with i = i-1+ i-2

        # if n<=2:#for n=1 and n=2 the output is always 1 and 2 respectively
        #     return n
        # dp = [0]*(n+1) #create a dp array kind of stuff of n+1 size  
        # dp[1]=1 #storing 1 adn 2 in it as it already had the pre defined values
        # dp[2]=2

        # for i in range(3,n+1):
        #     dp[i]= dp[i-1]+dp[i-2]#for 5 the no. of steps is always the last and secodn last to it 
        # return dp[n]
        