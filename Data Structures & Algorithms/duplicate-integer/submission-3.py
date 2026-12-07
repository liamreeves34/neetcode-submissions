class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        for value in nums:
            if dic.get(value) == value:
                return True
            dic[value] = value
        return False