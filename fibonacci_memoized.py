from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memoized(n: int) -> int:
    """
    Calculates the n-th Fibonacci number using recursion and memoization.
    This optimization ensures O(n) time complexity.
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    # The function calls itself, and lru_cache stores the result, 
    # preventing redundant calculations.
    return fibonacci_memoized(n - 1) + fibonacci_memoized(n - 2)

# Example Usage:
# print(f"Fib(7): {fibonacci_memoized(7)}")  # Output: 13 (0, 1, 1, 2, 3, 5, 8, 13)
# print(f"Fib(30): {fibonacci_memoized(30)}") # Calculates instantly due to caching
