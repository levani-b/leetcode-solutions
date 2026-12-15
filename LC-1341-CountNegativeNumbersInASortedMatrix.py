# LeetCode Problem: 1341. Count Negative Numbers In A Sorted Matrix
# https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/

class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        count = 0
        for i in range(m):
            for j in range(n - 1, -1, -1):
                if grid[i][j] < 0:
                    count += 1
                else:
                    break
        
        return count
