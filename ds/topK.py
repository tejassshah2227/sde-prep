import heapq
from typing import Counter, List
def topKFrequent(nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        print(f"count: {count}")
        # Step 2: Use a heap to find the k most frequent elements
        # Use a min-heap where we store (-frequency, element) to simulate a max-heap
        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            print(heap)            
            # If the heap exceeds size k, pop the smallest element
            if len(heap) > k:
                print("popping")
                heapq.heappop(heap)
                print(f"after popping: {heap}")
        
        # Step 3: Extract the elements from the heap
        return [item[1] for item in heap]

nums = [1,1,1,2,2,3,4,4,4,4]
k = 2
print(topKFrequent(nums, k))