#!/usr/bin/env python
# coding: utf-8

# In[3]:


get_ipython().run_cell_magic('markdown', '', '# **"FIRST PYTHON PROJECT"**\n# **"SIMPLE CALCULATOR"**\n')


# In[5]:


print("===== Simple Calculator =====")

while True:

    numbers = []

    count = int(input("\nHow many numbers do you want to enter? "))

    for i in range(count):
        number = float(input(f"Enter number {i + 1}: "))
        numbers.append(number)

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        result = sum(numbers)
        print("Result:", result)

    elif choice == "2":
        result = numbers[0]
        for number in numbers[1:]:
            result -= number
        print("Result:", result)

    elif choice == "3":
        result = 1
        for number in numbers:
            result *= number
        print("Result:", result)

    elif choice == "4":
        result = numbers[0]

        for number in numbers[1:]:
            if number == 0:
                print("Error: Cannot divide by zero.")
                break
            result /= number
        else:
            print("Result:", result)

    else:
        print("Invalid choice.")

    again = input("\nDo you want to calculate again? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using the calculator! ")
        break


# In[ ]:




