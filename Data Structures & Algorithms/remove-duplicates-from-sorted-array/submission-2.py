class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        #how much further the unseen ones are 
        left = 1

        for right in range(1,len(nums)):
            if nums[right] != nums[right-1]:
                nums[left] = nums[right]
                left += 1
        
        return left



        #[1,1,1,2]