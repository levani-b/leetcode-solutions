# LeetCode Problem: 2643. Row With Maximum Ones
# https://leetcode.com/problems/row-with-maximum-ones/

class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        res = []
        max_ones = 0
        curr_ones = 0
        max_idx = 0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                if mat[i][j] == 1:
                    curr_ones += 1
            if curr_ones > max_ones:
                max_idx = i
                max_ones = curr_ones
            curr_ones = 0
        
        return [max_idx, max_ones]
