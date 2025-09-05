# Task: Check for processed files using Bloom filter

## Description
Solution:
1. Generating unique file names of 255 characters.
2. Using a Bloom filter to efficiently store information about which files were processed.

## Bloom Filter Description
- A Bloom filter is a data structure that uses bitmaps and hash functions to check for the presence of an element.
- The main risk is the probability of false positives (an element may be marked as present when it is not present).

## How to run program
1. Clon repo:
    ```bash
    git clone https://github.com/<your-account>/bloom-filter-file-check.git
    cd bloom-filter-file-check
    ```
2. Run Python script:
    ```bash
    python main.py
    ```

## Results
For `N = 100_000`:
- Path generation time: 1.8857 seconds
- Time to add paths to filter: 1.2072 seconds
- Time to check added path: 0.0000 seconds
- Memory used by file names: 781.30 kb
- Memory used by Bloom filter: 117.00 kb

## Performance Analysis
- Bloom filter shows high efficiency in presence checks, but with low probability of false positive results.
- The filter parameters (bit array size and number of hash functions) were chosen to minimize false positives with a fixed memory footprint.

## Justification for the selected Bloom filter parameters
I suppose that expected number of elements (n) `N = 100_000` and there is one more parameter that need to define for optimization
Let's assume that the probability of false positives is low (P) - 1%
Now I can use formula to calculate:
Optimal filter size (m):
m = -(n * ln(P)) / (ln(2)^2)
Optimal number of hash functions (k):
k = (m / n) * ln(2)
The result of calculation:
m = -(100000 * ln(0.01)) / (ln(2)^2)
m = -(100000 * -4.605) / 0.48045
m ≈ 958 476 bit

k = (958476 / 100000) * ln(2)
k ≈ 9.585 * 0.693
k ≈ 6.64 ~ 7

So, according to calculations the most optimal Blume filter size is 958 476
and the most optimal number of hash functions is 7