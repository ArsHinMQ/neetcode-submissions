class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        counter = defaultdict(int)

        def count(n: int):
            if counter[n] == 0:
                if (n-1) not in nums:
                    counter[n] = 1
                else:
                    counter[n] = 1 + count(n-1)
            return counter[n]

        max_len = 0
        for n in nums:
            max_len = max(count(n), max_len)

        return max_len
            

        