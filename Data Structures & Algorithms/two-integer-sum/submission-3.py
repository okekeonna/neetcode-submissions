class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        vals = {}
        index = [0, 0]

        for i in range(len(nums)):
            other_num = target - nums[i]
            if other_num in vals:
                index[1] = i #gets the index of num
                index[0] = vals.get(other_num, 200) #gets the index of the other num
                return index
            else:
                vals[nums[i]] = i

