# Binary Search

## Topics Covered
- Introduction to Binary Search.
- Searching for an element in a sorted list.
- Finding the index of a target element.
- Finding the first occurrence of a duplicate element.
- Finding the last occurrence of a duplicate element.
- Counting occurrences using first and last indexes.
- Handling elements that are not present in the list.
- Understanding O(log n) time complexity.

## Practical Exercises
1. Check whether a target element exists.
2. Find the index of a target element.
3. Find the first occurrence of a target in a sorted list.
4. Find the last occurrence of a target in a sorted list.
5. Count duplicate occurrences efficiently.
6. Test the search functions with a target that does not exist.

## Key Learnings
- Binary Search works on sorted lists.
- The middle index is recalculated during every iteration.
- `low` and `high` help narrow down the search range.
- Finding the first and last occurrences requires continuing the search even after finding a match.
- The number of occurrences can be calculated using:

`count = last_index - first_index + 1`

## Time Complexity
- Binary Search: O(log n)
- Finding first and last occurrences: O(log n) overall.
- Counting occurrences after finding indexes: O(1).