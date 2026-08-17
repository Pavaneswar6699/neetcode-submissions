class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}

        i = 0
        while i < len(nums):
            needed = target - nums[i]

            if needed in mp:
                return [mp[needed], i]

            mp[nums[i]] = i
            i += 1