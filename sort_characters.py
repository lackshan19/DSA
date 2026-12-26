def sort_characters(input_string):

    hash_map = {}
    for char in input_string:
            hash_map[char] = hash_map.get(char, 0) + 1
    sorted_chars = sorted(hash_map.items(), key=lambda x: x[1], reverse=True)
    return ''.join([char * freq for char, freq in sorted_chars])
input_string = "tree"
print(sort_characters(input_string))