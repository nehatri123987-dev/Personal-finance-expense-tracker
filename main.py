# Expense Tracker Project

expensesList = [] #list of expenses in form of dictionary
print("Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice : "))

# 1. ADD EXPENSE
    if(choice == 1):
        date= input("Spent on which date?:")
        category= input("Enter the Category of Expense (Food, Travel, Makeup, Stationary):")
        description= input("Enter short description:")
        amount= float(input("Enter the amount :"))

        expense={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n Expense is added successfully")

# 2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expensesList)==0):
            print("No expenses added, go spend!")
        else:
            print("====Your total expense is====")
            count=1
            for eachExpense in expensesList:
                print(f"Expense Number{count} -> {eachExpense["date"]}, {eachExpense["category"]}, {eachExpense["description"]}, {eachExpense["amount"]} ")
                count= count+1

# 3. VIEW TOTAL SPENDING
    elif(choice == 3) :
        total=0
        for eachExpense in expensesList:
            total= total + eachExpense["amount"]

        print("\n TOTAL SPENDING = ", total)

# 4. USER EXIT

    elif(choice == 4) :
        print("Thank You!")
        break
    else:
        print("INVALID CHOICE! TRY AGAIN.")

    












