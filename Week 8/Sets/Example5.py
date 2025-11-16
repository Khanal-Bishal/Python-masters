# Exercise: Use Sets for Fast Deduplication and Membership Checking
# Background
# When the order of data items does not matter,
# using a set is usually much faster than a list for two common operations:
# Deduplication – Removing repeated items (O(n) for sets vs.
# potentially O(n²) for lists).
# Membership testing – Checking whether an element exists
# (O(1) average for sets vs. O(n) for lists).

# Complete the following tasks and answer the questions.

# A. Fast Deduplication (Order Not Important)
import time
import random

# Create a list with many duplicate elements
random.seed(0)
N = 100_000
data = [random.randint(0, 50_000) for _ in range(N)]  # lots of duplicates

# Task A1: Use a set to perform unordered deduplication


def fast_dedup_set(seq):
    # TODO: Use a set to remove duplicates and return the result
    return set(seq)


uniq_set = fast_dedup_set(data)

# Task A2: For comparison, build a baseline using list(set(...))
uniq_list_baseline = list(set(data))

print(len(data))                 # original length
print(len(uniq_set))             # number of unique elements (set)
print(len(uniq_list_baseline))   # number of unique elements (list baseline)
print(sorted(uniq_set) == sorted(uniq_list_baseline),
      "== True")  # check equivalence

# Questions A
# What should fill in the blank in fast_dedup_set?
# Why is set-based deduplication generally faster than using a list
# with “check-before-append” logic when order doesn’t matter?

# B. Membership Performance: List vs. Set

# Prepare a list of query values (half exist in the data, half do not)
queries = [random.randint(0, 100_000) for _ in range(20_000)]

# Prepare both list and set containers from the deduplicated result
container_list = list(uniq_set)   # unordered list
# TODO: use a set (recommend uniq_set directly)
container_set = uniq_set

# Task B1: Implement a membership test function


def has_all(container, items):
    # Return a list of booleans indicating whether each element exists in the container
    # TODO: use the "in" operator for membership checking
    return [container for x in items]

# Task B2: Compare runtime performance between list and set lookups


def time_run(fn, *args, repeat=3):
    best = float("inf")
    for _ in range(repeat):
        t0 = time.perf_counter()
        fn(*args)
        dt = time.perf_counter() - t0
        best = min(best, dt)
    return best


list_time = time_run(has_all, container_list, queries)
set_time = time_run(has_all, container_set,  queries)

print(f"list membership time (best of 3): {list_time:.6f}s")
print(f"set  membership time (best of 3): {set_time:.6f}s")
print("set faster? ", set_time < list_time)

# Questions B
# What should fill in the blanks for container_set and has_all?
# Explain why membership testing (in) is typically much faster with sets
# than with lists.
# If you adjust the ratio of “found” vs. “not found” elements in queries,
# how would it affect the timing difference between lists and sets?
