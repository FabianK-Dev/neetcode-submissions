class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        
        for i, val in enumerate(nums):
            remaining = target - val
            #print("nums_dict", nums_dict)
            #print("i", i, "val", val, "remaining", remaining)
            #print("remaining in nums_dict", remaining in nums_dict)

            if remaining in nums_dict:
                return [nums_dict[remaining], i]

            nums_dict[val] = i
