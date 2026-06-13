from basic_bubble_sort import bubble_sort
from optimized_bubble_sort import optimized_bubble_sort


test_cases = [
    ("Random Array", [64, 34, 25, 12, 22, 11, 90]),
    ("Already Sorted", [1, 2, 3, 4, 5]),
    ("Descending Order", [5, 4, 3, 2, 1]),
    ("All Elements Equal", [7, 7, 7, 7, 7]),
    ("Empty Array", []),
    ("Single Element", [42])
]

for name, arr in test_cases:
    print("\n" + "=" * 40)
    print(name)
    print("Original:", arr)

    print("Basic:", bubble_sort(arr.copy()))
    print("Optimized:", optimized_bubble_sort(arr.copy()))