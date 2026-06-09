def main():
    print("=" * 50)
    print("      DECODELABS INDUSTRIAL TRAINING KIT      ")
    print("          PROJECT 2: EXPENSE TRACKER          ")
    print("=" * 50)
    print("Instructions: Enter your expenses one by one.")
    print("Type 'exit' or 'quit' when you are finished.\n")

    # This variable acts as our Accumulator
    total_spent = 0.0
    expense_count = 0

    while True:
        # 1. Take continuous data entry from the user
        user_input = input("Enter an expense amount (or 'exit' to finish): ").strip()

        # 2. Check if the user wants to break out of the loop
        if user_input.lower() in ['exit', 'quit']:
            break

        # 3. Process the numerical data and handle logic errors
        try:
            expense = float(user_input)
            
            if expense < 0:
                print("Expenses cannot be negative. Please enter a valid amount.")
                continue
                    
            # The Core Key Skill: Accumulator logic
            total_spent += expense
            print(f"Added: {expense:.2f} | Current Running Total: {total_spent:.2f}\n")
        
        except ValueError:
            print("Invalid input! Please enter a valid number or type 'exit'.\n")

    
    # 4. Final Data Display
    print("\n" + "=" * 50)
    print("                FINAL SUMMARY                 ")
    print("=" * 50)
    print(f"Total Spent: {total_spent:.2f}")
    print("=" * 50)
    print("Thank you for completing Project 2 at DecodeLabs!")

if __name__ == "__main__":
    main()