def main():
    # Initialize accumulators
    total_rainfall = 0.0
    total_months = 0

    # Ask the user for the number of years
    years = int(input("Enter the number of years: "))

    # Outer loop: one iteration per year
    for year in range(1, years + 1):
        print(f"\nYear {year}:")

        # Inner loop: 12 months per year
        for month in range(1, 13):
            # Ask for rainfall for this month
            rainfall = float(input(f"  Enter inches of rainfall for month {month}: "))

            # Update totals
            total_rainfall += rainfall
            total_months += 1

    # Calculate average rainfall per month
    average_rainfall = total_rainfall / total_months

    # Display results
    print("\nRainfall Statistics for the Period")
    print("----------------------------------")
    print(f"Number of months: {total_months}")
    print(f"Total inches of rainfall: {total_rainfall:.2f}")
    print(f"Average rainfall per month: {average_rainfall:.2f} inches")


# This makes sure main() runs when you execute the file
if __name__ == "__main__":
    main()
