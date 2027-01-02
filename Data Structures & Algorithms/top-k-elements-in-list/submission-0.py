class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:             #count frequency
            if num not in count:
                count[num]= 1
            else:
                count[num]+=1    

        sorted_items = sorted(          #sort
            count.items(),
            key = lambda x : x[1],
            reverse = True
        ) 

        result = [item[0] for item in sorted_items[:k]]

        return result