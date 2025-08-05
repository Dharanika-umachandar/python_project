def check_even_odd(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"

def main():
    try:
        n = int(input("Enter an integer: "))
    except ValueError:
        print("That's not a valid integer.")
        return

    result = check_even_odd(n)
    print(f"{n} is {result}.")

if __name__ == "__main__":
    main()
