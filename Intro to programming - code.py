

def vendingMachine():

    count = 0
    TotalCredit = 0

    coinNum = int(input("How many coins or cash will you insert? "))

    while count < coinNum:
        coin = float(input("Coins and Cash accepted (5.0, 10.0, 20.0, 50.0, 100.0 AED): "))
        TotalCredit += coin      
        count += 1

    print("\nYou have AED", round(TotalCredit, 2), "credit\n")

    print("Choose your item:\n")
    print("1. Coca-Cola (5.00)")
    print("2. Chocolate (4.50)")
    print("3. Chips (6.00)")1
    print("4. Protein Bar (7.99)")
    print("5. Water (2.00)\n")

   
    item = int(input("Enter the number for your item: "))

    while item < 1 or item > 5:    
        print("This item is not available.")
        item = int(input("Enter the number for your item: "))

 
    prices = {1: 5.00, 2: 4.50, 3: 6.00, 4: 7.99, 5: 2.00}
    names = {1: "Coca-Cola", 2: "Chocolate", 3: "Chips", 4: "Protein Bar", 5: "Water"}

    cost = prices[item]
    FinalCredit = TotalCredit - cost

    print(f"\nYou now have a {names[item]}, costing AED {cost:.2f}.")
    print("You have", round(FinalCredit, 2), "credit remaining.\n")


vendingMachine()