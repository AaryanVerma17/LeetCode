class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        numbers = set(nums)
        for num in numbers:
            reverse = int(str(num)[::-1])
            if reverse not in numbers:
                return num
                
        return -1