"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy of the original list
    numbers = lst.copy()

    # Loop through the list
    for i in range(len(numbers)):
        swapped = False

        # Compare adjacent values
        for j in range(len(numbers) - i - 1):

            # Swap values if they are out of order
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        # Stop if the list is already sorted
        if not swapped:
            break

    return numbers


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # Return the list if it has one or no element
    if len(lst) <= 1:
        return lst.copy()

    # Find the middle of the list
    mid = len(lst) // 2

    # Divide and sort both halves
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[:mid])

    # Merge the sorted halves
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # Create an empty list for the sorted values
    result = []

    # Starting indexes both list
    i = 0
    j = 0

    # Compare values from both lists
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any remaining values
    result.extend(left[i:])
    result.extend(right[j:])

    # Return the merged list
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # create an unsorted list
    dataset1 = [45,12,78,23,9,56,31]

    # Display original and sorted lists
    print("Original List:", dataset1)
    print("Bubble Sort:", bubble_sort(dataset1))
    print("Merge Sort:", merge_sort(dataset1))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    dataset2 = [90,15,42,67,8,33,21]

    # Display original and sorted lists
    print("Original List:", dataset2)
    print("Bubble Sort:", bubble_sort(dataset2))
    print("Merge Sort:", merge_sort(dataset2))

    # Compare the results
    print("Matching Results:", bubble_sort(dataset2) == merge_sort(dataset2))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1
    print("Edge Case 1")
    empty_list = []

    # Both return an empty list
    print("Empty List:", empty_list)
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))


    # Edge Case 2
    print("\nEdge Case 2")
    duplicates = [5,3,5,2,3]

    # Both sort and keep duplicate values
    print("Empty List:", duplicates)
    print("Bubble Sort:", bubble_sort(duplicates))
    print("Merge Sort:", merge_sort(duplicates))

    print("\n=== REAL-WORLD SCENARIO ===")

    # Create a list of Car prices
    car_prices = [20000, 30000, 40000, 50000, 60000]

    # Sort car prices from lowest to highest
    print("Original Prices:", car_prices)
    print("Bubble Sort:", bubble_sort(car_prices))
    print("Merge Sort:", merge_sort(car_prices))



if __name__ == "__main__":
    main()