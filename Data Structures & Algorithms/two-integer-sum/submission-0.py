class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = { val: i for i, val in enumerate(nums) }
        print(nums_dict)

        for val in nums_dict:
            i = nums_dict[val]
            remaining = target - val

            if remaining in nums_dict:
                remaining_i = nums_dict[remaining]
                return [i, remaining_i]