# LeetCode Problem: 941. Valid Mountain Array
# https://leetcode.com/problems/valid-mountain-array/
class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        if len(arr) < 3:
            return False
        increasing = 0
        for i in range(1,len(arr)):
            if arr[i - 1] < arr[i]:
                increasing += 1
            else:   
                break
        
        if increasing + 1 == len(arr):
            return False
    
        if increasing == 0:
            return False

        for i in range(increasing + 1, len(arr)):
            if arr[i - 1] <= arr[i]:
                return False
    
        return True
