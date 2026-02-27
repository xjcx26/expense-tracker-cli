import json

class ExpenseManager:
    def __init__(self, filename):
        self.filename = filename
        self.expenses = self.load_expenses()
    
    def load_expenses(self):
        try:
            with open(self.filename, "r") as file:
                expenses = json.load(file)
                return expenses
        except FileNotFoundError:
            return []
        
    def save_expenses(self):
        with open(self.filename,"w") as file:
            json.dump(self.expenses,file, indent=4, ensure_ascii=False)

    def add_expense(self,description,amount,category):
        new_data = {"description": description, "amount" : amount, "category":category}
        self.expenses.append(new_data)
        self.save_expenses()   

    def get_expenses(self):
        return list(self.expenses)
            
    def filter_expenses(self,category):
        filtered = [expense for expense in self.expenses if expense['category']==category]
        return filtered
    
    def summarise_expenses(self):
        pass

    def delete_expense(self):
        pass

def display_expenses(expenses):
    if not expenses:
        print("No expenses to view")
    else:
        print("Your Expenses:")
        for i,expense in enumerate(expenses, start=1):
            print(f"{i}. {expense['description']}\nAmount: {expense['amount']}\nCategory: {expense['category']}")

def handler_add():
    try:
        description = input("Please input the expenses description: ")
        amount = float(input("Please input the expense amount (£):"))
        category = input("Please input one of the following categories (Food, Transport, Entertainment): ")
        tracker.add_expense(description,amount,category)
    except ValueError as e:
        print(f"Error: {e}")

def handler_view():
    display_expenses(tracker.get_expenses())

def handler_filter():
        category = input("Please input one of the following categories (Food, Transport, Entertainment): ")
        display_expenses(tracker.filter_expenses(category))


actions = {
}

def show_menu():
    pass

tracker = ExpenseManager("expenses.json")


while True:
    print("Welcome to your Expense Tracker Program!")
    break