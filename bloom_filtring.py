import hashlib

class BloomFilter:
    def __init__(self, size, hash_count):  # the size of the massive and the number of hash-functions as a parameters
        self.size = size
        self.hash_count = hash_count
        self.bit_array = [0] * size

# to add element in the filter we use add
    def add(self, item):
        for hash_value in self._hashes(item):
            self.bit_array[hash_value] = 1

# to generate a set of hashes for an element
    def _hashes(self, item):
        result = []
        for i in range(self.hash_count):
            hash_i = int(hashlib.md5((item + str(i)).encode()).hexdigest(), 16)
            result.append(hash_i % self.size)
        return result

# to check if element exist in the filter or not
    def contains(self, item):
        return all(self.bit_array[hash_value] == 1 for hash_value in self._hashes(item))