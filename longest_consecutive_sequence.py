def longest_consecutive_sequence(nums):
    hashmap = set(nums)
    longest_streak = 0
    for num in hashmap:
        if num-1 not in hashmap:
            current_num = num
            current_streak = 0

            while current_num  in hashmap:
                current_num += 1
                current_streak += 1

            longest_streak = max(longest_streak, current_streak)

    return longest_streak

nums = [100, 4, 200, 1, 3, 2]
print(longest_consecutive_sequence(nums))