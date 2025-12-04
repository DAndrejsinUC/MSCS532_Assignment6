import random
import time

def deterministic_select(arr, k):
    """
    Returns the k-th smallest element of arr (0-based index)
    using the Median of Medians algorithm.
    Worst-case O(n) time.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k out of range")

    def select(lst, k):
        n = len(lst)
        if n <= 5:
            # small base case: sort and pick
            return sorted(lst)[k]

        # Step 1: divide into groups of 5 and find medians
        groups = [lst[i:i+5] for i in range(0, n, 5)]
        medians = [sorted(g)[len(g)//2] for g in groups]

        # Step 2: recursively find median of medians (pivot)
        pivot = select(medians, len(medians) // 2)

        # Step 3: partition around pivot
        lows = [x for x in lst if x < pivot]
        highs = [x for x in lst if x > pivot]
        pivots = [x for x in lst if x == pivot]

        if k < len(lows):
            return select(lows, k)
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            return select(highs, k - len(lows) - len(pivots))

    # work on a copy so original arr isn't modified
    return select(list(arr), k)


def randomized_select(arr, k):
    """
    Returns the k-th smallest element of arr (0-based index).
    Expected O(n) time.
    """
    if not 0 <= k < len(arr):
        raise IndexError("k out of range")

    def quickselect(lst, k):
        if len(lst) == 1:
            return lst[0]

        pivot = random.choice(lst)

        lows = [x for x in lst if x < pivot]
        highs = [x for x in lst if x > pivot]
        pivots = [x for x in lst if x == pivot]

        if k < len(lows):
            return quickselect(lows, k)
        elif k < len(lows) + len(pivots):
            # k-th smallest is equal to the pivot
            return pivot
        else:
            # in highs, adjust k
            return quickselect(highs, k - len(lows) - len(pivots))

    # work on a copy so original arr isn't modified
    return quickselect(list(arr), k)


def generate_number_list(n: int, list_type: str) -> list:
    """
    Generate a list of n numbers based on the specified type.
    
    Args:
        n (int): The number of elements to generate
        list_type (str): Type of list to generate ('ascending', 'descending', 'random', or 'duplicates')
        
    Returns:
        list: Generated list of numbers
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
        
    if list_type.lower() not in ['ascending', 'descending', 'random', 'duplicates']:
        raise ValueError("list_type must be 'ascending', 'descending', 'random', or 'duplicates'")
    
    if list_type.lower() == 'ascending':
        return list(range(1, n + 1))
    elif list_type.lower() == 'descending':
        return list(range(n, 0, -1))
    elif list_type.lower() == 'duplicates':
        # Generate a list with many duplicates by using a smaller range
        # This will ensure many numbers are repeated
        return [random.randint(1, n // 4) for _ in range(n)]
    else:  # random
        return random.sample(range(1, n * 2), n)  # Using n*2 to have a wider range of numbers

if __name__ == "__main__":
    # Simple runner: test on five sizes and compare one-to-one.
    sizes = [100_000, 1_000_000, 2_000_000]

    print('\nSimple selection comparison: deterministic_select vs randomized_select')
    print('Each line: size, det_time (s), rand_time (s), match')

    types = ['ascending', 'descending', 'random', 'duplicates']

    for t in types:
        # quiet grouping header
        print(f'\nType: {t}')
        for n in sizes:
            # generate list for this scenario; choose median index
            # seed for reproducibility on random/duplicates
            if t in ('random', 'duplicates'):
                random.seed(0)

            arr = generate_number_list(n, t)
            k = n // 2

            t0 = time.perf_counter()
            det_res = deterministic_select(list(arr), k)
            det_time = time.perf_counter() - t0

            t1 = time.perf_counter()
            rand_res = randomized_select(list(arr), k)
            rand_time = time.perf_counter() - t1

            match = (det_res == rand_res)

            # Simple, plain print — no fancy formatting
            print(f'{n}, {t}, {det_time:.6f}, {rand_time:.6f}, {match}')

    # Done. This script prints five simple lines comparing deterministic
    # and randomized selection on random lists of increasing sizes.

