#Write a Python program to get the largest number from a list.

# # Program 1:
# numbers = [12,45,23,67,89,34]
# largest = max(numbers)
# print("The largest number is: ",largest)

# Program 2:
numbers = [15,2,78,34,56,90,11]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("The largest number is:",largest)

# Program 3:
def find_largest():
    # Takes a list of numbers from the users and prints the largest number.
    try:
        numbers = list(map(int.input("Enter numbers seperated by space: ").split()))
        if not numbers:
            print("The list is empty. Please enter valid numbers.")
            return
        largest = max(numbers)
        print("The largest number is: ",largest)
except ValueError:
    print("Invalid input . Please")