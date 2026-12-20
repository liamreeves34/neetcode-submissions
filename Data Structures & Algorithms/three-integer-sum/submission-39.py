class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #Edge cases:
        if len(nums) < 3:       #if there are less than three elements in nums the list is improperly configured
            return list(list()) 
        
        returnlist = []
        nums.sort()

        for i in range(len(nums)):
            if nums[i] > 0: #any starting number above 0 means we won't be able to sum to 0 as the list is sorted.
                break
            if i > 0 and nums[i] == nums[i - 1]: #we have already checked all triplets starting with this number
                continue 

            l = i + 1
            r = len(nums) - 1
            while l < r:
                triplet = nums[i] + nums[l] + nums[r]

                if triplet == 0:  # fill returnlist with a triplet if sums to 0
                    returnlist.append([nums[i], nums[l], nums[r]]) 
                    l+=1
                    while l < r and nums[l] == nums[l - 1]:
                        l+=1
                elif triplet > 0: # > 0 means we need to decrease the sum so decrease r
                    r -= 1
                elif triplet < 0: # < 0 means we need to increase the sum, so increase l
                    l += 1

        return returnlist