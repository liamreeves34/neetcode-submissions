class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) <= 1:
            return list()

        seen = {}
        for i, number in enumerate(nums):
            comp = target - number 
            if comp in seen:
                return [seen.get(comp), i]
            
            seen[number] = i



        return list()