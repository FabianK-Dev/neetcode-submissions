class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        _dict = {}
        for el in nums:
            if str(el) not in _dict:
                _dict[str(el)] = 0
            _dict[str(el)] += 1
            if _dict[str(el)] >= 2:
                return True
        return False