# LeetCode Problem: 2149. Rearrange Array Elements By Sign
# https://leetcode.com/problems/rearrange-array-elements-by-sign/

class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        writeP = 0
        writeM = 1

        res = [0] * len(nums)
        for num in nums:
            if num > 0:
                res[writeP] = num
                writeP += 2
            else:
                res[writeM] = num
                writeM += 2
        
        return res
