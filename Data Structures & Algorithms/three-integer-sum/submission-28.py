class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #Edge cases:
        if len(nums) < 3:       #if there are less than three elements in nums the list is improperly configured
            return list(list()) 
        
        returnlist = []
        sorted_nums = sorted(nums)

        for i in range(len(sorted_nums)):
            if sorted_nums[i] > 0: #any starting number above 0 means we won't be able to sum to 0 as the list is sorted.
                break
            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]: #we have already checked all triplets starting with this number
                continue 

            l = i + 1
            r = len(sorted_nums) - 1
            while l < r:
                if l - 1 > i and sorted_nums[l] == sorted_nums[l - 1]:
                    l+=1
                    continue
                if r + 1 < len(sorted_nums) and sorted_nums[r] == sorted_nums[r + 1]:
                    r-=1
                    continue 

                if sorted_nums[i] + sorted_nums[l] + sorted_nums[r] == 0:  # fill returnlist with a triplet if sums to 0
                    returnlist.append([sorted_nums[i], sorted_nums[l], sorted_nums[r]]) 
                    l += 1
                elif sorted_nums[i] + sorted_nums[l] + sorted_nums[r] > 0: # > 0 means we need to decrease the sum so decrease r
                    r -= 1
                elif sorted_nums[i] + sorted_nums[l] + sorted_nums[r] < 1: # < 0 means we need to increase the sum, so increase l
                    l += 1
                
        return returnlist