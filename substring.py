"""
Write a python function, find_ten_substring(num_str) which accepts a string and returns the list of 10-substrings of that string.
A 10-substring of a number is a substring of its digits that sum up to 10.
"""


def find_ten_substring(num_str):
    result_list = []
    length = len(num_str)

    for i in range(length):
        for j in range(i + 1, length + 1):
            substring = num_str[i:j]

            int_list = []
            for k in substring:
                int_list.append(int(k))

            sum_digits = sum(int_list)

            # Check if the sum of digits is 10
            if sum_digits == 10:
                result_list.append(substring)

    return result_list


num_str = "2825302"
print("The number is:", num_str)
result_list = find_ten_substring(num_str)
print(result_list)
