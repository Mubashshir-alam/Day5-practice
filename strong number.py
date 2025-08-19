"""Write a Python function to find all the Strong numbers in a given list of numbers.
Write another function to find and return the factorial of a number. Use it to solve the problem.
Example:
A number is considered to be a Strong number if sum of the factorial of its digits is equal to the number itself.
145 is a Strong number as 1! + 4! + 5! = 145. """

def factorial(number):
    if number == 1 or number == 0:
        return 1
    else:
        return number * factorial(number - 1)


def find_strong_numbers(num_list):
    strong_numbers = []
    for num in num_list:
        num_str = str(num)
        sum_of_factorials = 0
        for digit in num_str:
            digit_int = int(digit)
            digit_factorial = factorial(digit_int)
            sum_of_factorials += digit_factorial
        if sum_of_factorials == num:
            strong_numbers.append(num)
    return strong_numbers


num_list = [145, 375, 100, 2, 10]
strong_num_list = find_strong_numbers(num_list)
print(strong_num_list)