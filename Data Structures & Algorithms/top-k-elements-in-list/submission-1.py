class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            freq_dict[num] = freq_dict.get(num, 0) + 1
        
        freq_pairs = list(freq_dict.items())
        freq_pairs = sorted(freq_pairs, key=lambda x: x[1], reverse=True)
        res = [i[0] for i in freq_pairs[:k]]
        return res
