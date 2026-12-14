# LeetCode Problem: 832. Flipping an Image
# https://leetcode.com/problems/flipping-an-image/

class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        def reverse_array(arr):
            left, right = 0, len(arr) - 1
            while left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
            return arr

        for i in range(len(image)):
            reverse_array(image[i])
        
        for i in range(len(image)):
            for j in range(len(image)):
                if image[i][j] == 0:
                    image[i][j] = 1
                else:
                    image[i][j] = 0
        
        return image
