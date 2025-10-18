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


def main():
    n = 0  # Initialize

    while True:
        print("\n ---- Fibonacci Series ---- ")
        print("1. Fibonacci using Loop")
        print("2. Fibonacci using Function")
        print("3. Fibonacci using Recursion")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '4':
            print(" Exiting program.")
            break


        try:
            n = int(input("Enter the number of terms: "))
            if n <= 0:
                print("Please enter a positive integer.")
                continue
        except ValueError:
            print(" Invalid input! Please enter a valid number.")
            continue
        if choice == '1':
            print("\n Fibonacci Series using Loop:")
            print(fibonacci_loop(n))

        elif choice == '2':
            print("\n Fibonacci Series using Function:")
            print(fibonacci_function(n))

        elif choice == '3':
            print("\n Fibonacci Series using Recursion:")
            series = [fibonacci_recursion(i) for i in range(n)]
            print(series)

        else:
            print(" Invalid choice! Please enter between 1 and 4.")

if __name__ == "__main__":
    main()

