class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #auto reject cases (numbers <=1 or target is NoneType)
        if len(numbers) <= 1:
            return list()

        left = 0
        right = len(numbers) - 1

        #since this list is sorted moving the left pointer increases the sum and moving right pointer decreases the sum. Thus we can see whether we are above or below the target to inform our next action
        for i in range(len(numbers)):
            if left >= right:
                return list()
            elif numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif numbers[left] + numbers[right] < target:
                left+=1
            elif numbers[left] + numbers[right] > target:
                right-=1

