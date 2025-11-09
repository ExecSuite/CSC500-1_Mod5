def main():
    # Ask the user for the number of books purchased
    books = int(input("Enter the number of books purchased this month: "))

    # Decide how many points to award
    if books < 0:
        print("Invalid input: number of books cannot be negative.")
        return  # End the program early

    if books == 0:
        points = 0
    elif books <= 2:
        points = 5
    elif books <= 4:
        points = 15
    elif books <= 6:
        points = 30
    else:  # 7 or more books
        points = 60

    # Display the result
    print(f"You have earned {points} points this month.")


if __name__ == "__main__":
    main()
