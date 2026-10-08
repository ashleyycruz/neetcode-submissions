class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:     
        res = 0
        curSum = 0
        preFixSums = {0 : 1}

        for n in nums: 
            curSum += n 
            diff = curSum - k 

            res += preFixSums.get(diff, 0)
            preFixSums[curSum] = 1 + preFixSums.get(curSum, 0)

        return res    
        


                



            








