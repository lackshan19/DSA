def topKFrequent(nums, k):
    hashmap = {}

    for num in nums:
        hashmap[num] = hashmap.get(num, 0) + 1

    sorted_nums = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)

    return [num for num, freq in sorted_nums[:k]]


nums = [1, 1, 1, 2, 2, 3]
k = 3
print(topKFrequent(nums, k))