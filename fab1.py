import time

def fibonacci_loop(n):
    x, y = 0, 1
    result = []
    for _ in range(n):
        result.append(x)
        x, y = y, x + y
    return result


def fibonacci_function(n):
    x, y = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(x)
        x, y = y, x + y
    return sequence


def fibonacci_recursion(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursion(n - 1) + fibonacci_recursion(n - 2)


def show_complexity(choice):
    """Print time complexity explanation."""
    print("\n Time Complexity Analysis:")
    if choice == '1':
        print(" Loop Method → Time Complexity: O(n), Space Complexity: O(1)")
    elif choice == '2':
        print(" Function Method → Time Complexity: O(n), Space Complexity: O(1)")
    elif choice == '3':
        print(" Recursion Method → Time Complexity: O(2^n), Space Complexity: O(n)")


def main():
    while True:
        print("\n===============================")
        print("    Fibonacci Series Menu   ")
        print("===============================")
        print("1. Fibonacci using Loop")
        print("2. Fibonacci using Function")
        print("3. Fibonacci using Recursion")
        print("4. Exit")
        print("===============================")

        choice = input(" Enter your choice (1-4): ")

        if choice == '4':
            print(" Exiting program. Goodbye!")
            break

        try:
            n = int(input("Enter the number of terms: "))
            if n <= 0:
                print("  Please enter a positive integer.")
                continue
        except ValueError:
            print(" Invalid input! Please enter a number.")
            continue

        # Execute choice & calculate execution time
        start_time = time.time()

        if choice == '1':
            print("\n Fibonacci Series using Loop:")
            result = fibonacci_loop(n)
        elif choice == '2':
            print("\n Fibonacci Series using Function:")
            result = fibonacci_function(n)
        elif choice == '3':
            if n > 30:
                print(" Warning: Recursion for large n is slow (exponential time).")
            print("\n Fibonacci Series using Recursion:")
            result = [fibonacci_recursion(i) for i in range(n)]
        else:
            print(" Invalid choice! Please enter a number between 1 and 4.")
            continue

        end_time = time.time()
        execution_time = end_time - start_time

        # Display results
        print(result)
        print(f"\n Execution Time: {execution_time:.6f} seconds")
        show_complexity(choice)

        again = input("\nDo you want to try another option? (y/n): ").lower()
        if again != 'y':
            print(" Thank you for using the program!")
            break


if __name__ == "__main__":
    main()
