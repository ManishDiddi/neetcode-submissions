class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            freq_dict[num] = freq_dict.get(num, 0) + 1
        
        # freq_pairs = list(freq_dict.items())
        # freq_pairs = sorted(freq_pairs, key=lambda x: x[1], reverse=True)
        # res = [i[0] for i in freq_pairs[:k]]
        # return res

        # using heap
        # swap pairs because heap sorts based on first value of the pair and uses second only as tiebreaker
        # freq_dict = [(i[1],i[0]) for i in freq_dict.items()]

        # heap = []
        # for pair in freq_dict:
        #     heapq.heappush(heap, pair)
        #     if len(heap) > k:
        #         heapq.heappop(heap)

        # return [i[1] for i in heap]

        # using bucket sort
        bucket = [[] for _ in range(len(nums)+1)]

        for name, count in freq_dict.items():
            bucket[count].append(name)

        res = []
        for i in range(len(nums), 0, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res