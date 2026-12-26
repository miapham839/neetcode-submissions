class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # k: pointer to keep track of the next available slot
        # k is also the count at the end
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k

