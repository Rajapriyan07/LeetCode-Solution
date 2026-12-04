class Solution:
    def get_profit(self, i, l, nums, cache):
        if i >= l:
            return 0

        if cache[i] != -1:
            return cache[i]


        p1 = self.get_profit(i + 2, l, nums, cache)
        p2 = self.get_profit(i + 3, l, nums, cache)


        profit = nums[i] + max(p1, p2)
        cache[i] = profit


        return profit


    def rob(self, nums: list[int]) -> int:
        l = len(nums)
        cache = [-1] * l


        p1 = self.get_profit(0, l, nums, cache)
        p2 = self.get_profit(1, l, nums, cache)


        return max(p1, p2)