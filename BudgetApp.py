class Category:
    def __init__(self,name):
        self.name = name 
        self.ledger = []
    def deposit(self,amount,description=""):
        self.ledger.append({"amount": amount,"description": description})
    def withdraw(self,amount,description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False 
    def get_balance(self):
        total_balance = sum(item["amount"] for item in self.ledger)
        return total_balance
    def transfer(self,amount,category_instance):
        if self.withdraw(amount,f"Transfer to {category_instance.name}"):
            category_instance.deposit(amount, f"Transfer from {self.name}")
            return True
        return False
    def check_funds(self,amount):
        return amount <= self.get_balance()
    def __str__(self):
        output = f"{self.name:*^30}\n"
        for item in self.ledger:
            desc = item['description'][:23]
            amt = f"{item['amount']:.2f}"[:7]
            output += f"{desc:<23}{amt:>7}\n"
        output += f"Total: {self.get_balance():.2f}"
        return output

def create_spend_chart(categories):
    spending = []
    for cat in categories:
        withdrawals = 0 
        for item in cat.ledger:
            if item["amount"] <0:
                withdrawals += abs(item["amount"])
        spending.append(withdrawals)
    total_spent = sum(spending)
    
    percentages = []
    for spent in spending:
        if total_spent>0:
            pct = int((spent/total_spent*100) + 1e-9)
            pct = (pct//10)*10
        else:
            pct = 0
        percentages.append(pct)
    
    chart = "Percentage spent by category\n"
    
    for i in range (100, -1, -10):
        chart += f"{i:>3}| "
        for pct in percentages:
            if pct >= i:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"    
    chart += "    "+"-"*(3 * len(categories) + 1) + "\n"
    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        chart += "     "
        for cat in categories:
            if i < len(cat.name):
                chart += f"{cat.name[i]}  "
            else:
                chart += "   "
        if i< max_len -1:
            chart += "\n"
    return chart    
    
#Test the app
food = Category("Food")
food.deposit(1000,"initial deposit")
food.withdraw(10.15,"groceries")
food.withdraw(15.89,"restaurant and more food for dessert")
clothing = Category("Clothing")
food.transfer(50, clothing)
clothing.withdraw(25.55)
clothing.withdraw(100)
auto = Category("Auto")
auto.deposit(1000, "initial deposit")
auto.withdraw(15)
print(food)
print(clothing)
print(auto)
print(create_spend_chart([food, clothing, auto]))















