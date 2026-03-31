print ("Pattern Generator and Number Analyzer!")
def pattern_generator():
    print("\nPattern Types:")
    print("1. Right Triangle")
    print("2. Inverted Triangle")

    choice = input("Enter your choice (1 or 2):")
    rows = int(input("Enter the number of rows:"))
    print("\nPattern:")

    if choice == "1":
        for i in range(1, rows +1):
            print("*" * i)

    elif choice == "2":
        for i in range(rows ,0 , -1):
                print("*" * i)

    else:     print("Invalid choice! Please select 1 or 2")          

def number_analyzer():
    while True:
        print("\nNumber Analyzer")
        print("1. Analyze a range of numbers")
        print("2. Back to Main Menu")

        choice = input("Enter your choice (1 or 2): ")

        if choice == "1":
            start = int(input("Enter the start number: "))
            end = int(input("Enter the end number: "))

            if start > end:
                print("Invalid input! Start number should not be greater than end number.")
            else:
                even_count = 0
                odd_count = 0
                total_sum = 0

                print("\nAnalysis Result:")
                for num in range(start, end + 1):
                    if num % 2 == 0:
                        print(f"Number {num} is Even")
                        even_count += 1
                    else:
                        print(f"Number {num} is Odd")
                        odd_count += 1
                        total_sum += num

                print("\nSummary:")
                print(f"Count of Even numbers: {even_count}")
                print(f"Count of Odd numbers: {odd_count}")
                print(f"Sum of Odd numbers: {total_sum}")

        elif choice == "2":
            break

        else:
            print("Invalid choice! Please try again.")
def main():
     while True:
        print("\n========== MAIN MENU ==========")
        print("1. Generate a Pattern")
        print("2. Analyze a Range of Numbers")
        print("3. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            pattern_generator()

        elif choice == "2":
            number_analyzer()

        elif choice == "3":
            print("\nExiting the program. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


main()      
         
