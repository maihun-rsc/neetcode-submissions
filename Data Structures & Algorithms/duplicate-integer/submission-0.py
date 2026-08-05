class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        for x in nums:
            if x not in dic.keys():
                dic[x] = 1
            else:
                dic[x] += 1
        for x in nums:
            if dic[x] > 1:
                return True
        return False
