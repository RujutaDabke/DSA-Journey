# Print Even Numbers: Write a Python program that uses a for loop to print all even numbers between 1 and 20 (inclusive).
for i in range(1, 21):
        if i % 2 == 0:
            print(i)
            
#Sum of List Elements: Given a list of numbers, use a for loop to calculate and print the sum of all elements in the list.
numbers = [10, 20, 30, 40, 50]
total_sum = 0
for num in numbers:
    total_sum += num
    print(f"The sum of the numbers is: {total_sum}")

#Reverse a String: Write a Python program that takes a string as input and uses a for loop to print the string in reverse order.
    input_string = "Python"
    reversed_string = ""
    for char in input_string:
        reversed_string = char + reversed_string
    print(f"The reversed string is: {reversed_string}")

#Multiplication Table: Use a for loop to print the multiplication table for a given number (e.g., 7) up to 10.
    number = 7
    for i in range(1, 11):
        product = number * i
        print(f"{number} x {i} = {product}")
        
#Count Vowels: Write a Python program that takes a string and uses a for loop to count the number of vowels (a, e, i, o, u, case-insensitive) in the string.
    text = "Hello World"
    vowels = "aeiouAEIOU"
    vowel_count = 0
    for char in text:
        if char in vowels:
            vowel_count += 1
    print(f"Number of vowels: {vowel_count}")