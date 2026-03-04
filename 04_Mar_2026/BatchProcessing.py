# [1, 2, 3 , 4, 5, 6, 7, 8, 9, 10]
#
# [1, 2, 3]
# [4, 5, 6]
# [7, 8, 9]
# [10]


def generate_batch(data, size):
    for i in range(0, len(data), size):
        yield data[i:i + size]

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for ele in generate_batch(data, 3):
    print(ele)


def sliding_window(data, window_size):
    for i in range(len(data)-window_size):
        yield data[i:i+window_size]


for ele in sliding_window(data, 3):
    print(ele)