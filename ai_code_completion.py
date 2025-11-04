# AI-Powered Code Completion
# Task: Sort a list of dictionaries by a specific key
# Comparison: AI-suggested vs manual implementation
# Author: [Your Name]
# Date: [YYYY-MM-DD]

# --- AI-Suggested Code (GitHub Copilot Example) ---
def sort_dict_list(data, key):
    """
    Sorts a list of dictionaries by the specified key using Python's built-in sorted().
    Efficient and concise.
    """
    return sorted(data, key=lambda x: x[key])


# --- Manual Implementation ---
def manual_sort_dict_list(data, key):
    """
    Sorts a list of dictionaries by the specified key using a manual bubble sort algorithm.
    Less efficient than the AI-generated version.
    """
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j][key] > data[j + 1][key]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


# --- Example Usage ---
if __name__ == "__main__":
    people = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 20},
        {"name": "Charlie", "age": 30}
    ]

    print("AI-Suggested Sort:")
    print(sort_dict_list(people, "age"))

    print("\nManual Sort:")
    print(manual_sort_dict_list(people, "age"))


# --- Analysis (200 Words) ---
"""
The AI-generated implementation from GitHub Copilot uses Python’s built-in `sorted()` 
function with a lambda expression as the key. This approach is concise, efficient, 
and leverages Python’s Timsort algorithm, which has an average and worst-case time 
complexity of O(n log n). It also provides stability—items with equal keys maintain 
their relative order—making it ideal for sorting complex structures such as dictionaries.

The manual implementation uses a bubble sort algorithm that repeatedly compares and 
swaps adjacent elements. While this demonstrates sorting logic, it has an average and 
worst-case time complexity of O(n²), making it significantly slower for large datasets. 
It also requires more code and manual index handling, increasing potential errors.

Therefore, the AI-suggested version is more efficient, readable, and maintainable. 
It showcases how AI-powered code completion tools like GitHub Copilot can provide 
optimal, Pythonic solutions that follow best practices, saving developers time and 
ensuring high performance and cleaner code overall.
"""
