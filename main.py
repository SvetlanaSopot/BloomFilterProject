import time
import sys
from bloom_filtring import BloomFilter
from name_generation import generate_file_names

def main():
    # Please specify parameters:
    N = 100_000  # The number of file names
    bloom_filter_size = 958_476  # filter's size
    hash_functions_count = 7  # the number of hash-functions

    # name generation
    start_time = time.time()
    file_names = generate_file_names(N)
    generation_time = time.time() - start_time

    # Checking the volume of memory for the file names
    memory_used_by_file_names = sys.getsizeof(file_names)

    bloom_filter = BloomFilter(size=bloom_filter_size, hash_count=hash_functions_count)

    start_time = time.time()
    for file_name in file_names:
        bloom_filter.add(file_name)
    addition_time = time.time() - start_time

    # Let's check the existence of files in the Bloom filter
    # To check we will use 2 files: file which has already been added; file which was not added (new file)
    test_file = file_names[0]
    new_file = "new_test_file_name" * 20

    start_time = time.time()
    found_in_filter = bloom_filter.contains(test_file)
    contains_time = time.time() - start_time

    if not found_in_filter:
        print(f"File was not found in the Bloom Filter: {test_file}")
    else:
        print(f"Processed file is in the Bloom Filter")

    start_time = time.time()
    not_found_in_filter = bloom_filter.contains(new_file)
    not_contains_time = time.time() - start_time

    if not not_found_in_filter:
        print(f"File was not found in the Bloom Filter: {new_file}")
    else:
        print(f"Processed file is in the Bloom Filter")

    # memory used for filter
    memory_used_by_bloom_filter = bloom_filter.size / 8  # in the bytes

    # Вывод результатов
    print("==== RESULTS ====")
    print(f"Path generation time: {generation_time:.4f} seconds")
    print(f"Time to add paths to filter: {addition_time:.4f} seconds")
    print(f"Time to check added path: {contains_time:.4f} seconds")
    print(f"Time to check missing path: {not_contains_time:.4f} seconds")
    print(f"Memory used by file names: {memory_used_by_file_names / 1024:.2f} kb")
    print(f"Memory used by Bloom filter: {memory_used_by_bloom_filter / 1024:.2f} kb")

if __name__ == "__main__":
    main()