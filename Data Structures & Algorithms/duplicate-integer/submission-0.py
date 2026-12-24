class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        match = {}
        for i in nums:
            if match.get(i):
                match[i]+=1
            else:
                match[i]=1
        for i in match:
            if match[i] >1:
                return True
        return False
n = [1,2,3,3]
a = Solution()
b = a.hasDuplicate(n)
print(b)