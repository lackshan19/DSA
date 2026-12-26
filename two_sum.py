def twoSum(nums, target):

    hashmap = {}

    for i in range(len(nums)):

        difference = target - nums[i]

        if difference in hashmap:
            return [hashmap[difference], i]

        hashmap[nums[i]] = i


nums = [2, 7, 11, 15]
target = 9

print(twoSum(nums, target))