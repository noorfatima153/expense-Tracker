from datetime import datetime
c1_count = 0
c2_count = 0
c3_count = 0
c4_count = 0
c5_count = 0
c6_count = 0
c1 = "food and drinks"
c2 = "transportation"
c3 = "housing"
c4 = "education"
c5 = "shopping"
c6 = "other"

import csv
class transaction:
   global c1_count ,c2_count ,c3_count ,c4_count ,c5_count ,c6_count 
   global c1,c2,c3,c4,c5,c6
   def add_transaction(self): 
    global c1_count, c2_count, c3_count, c4_count, c5_count, c6_count
    self.amount = input("do you want to enter income or expense :")
    if (self.amount == "expense"):
     self.category = input(f"choose category:\n1.{c1}\n2.{c2}\n3.{c3}\n4.{c4}\n5.{c5}\n6.{c6}\n(enter 1-6)")
                         
    elif(self.amount == "income"):
       self.category = int(input("choose category:\n1.salary\n2.freelace/sidejob\n3.business\n4.gifts\n5.investments\n6.other\n(enter 1-6)"))
    self.amt = int(input("enter your amount:"))
    
    self.category_choice = self.category 
    match self.category_choice:
     case 1:
       self.category_choice = c1
       c1_count+=1
     case 2:
       self.category_choice =c2
       c2_count+=1
     case 3:
       self.category_choice = c3
       c3_count+=1
     case 4:
       self.category_choice = c4
       c4_count+=1
     case 5:
       self.category_choice = c5
       c5_count+=1
     case 6:
       self.category_choice = c6
       c6_count+=1


    

    
   
class Expense_tracker:


  def __init__(self):
   self.transactions = [] 

   
  def add_t(self):
    t = transaction()
    t.add_transaction()
    self.transactions.append(t)
    with open("python.csv" , "a") as f:
      writer = csv.writer(f)
      writer.writerow([
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    t.amount,
    t.category_choice,
    t.amt
    ])


  def view_transaction(self): 
   if not self.transactions:
     print("no transactions made yet.") 
   else:  
    for idx,t in enumerate(self.transactions,1):
     print(f"type = {t.amount} , amount = {t.amt} , category = {t.category_choice}")


  def view_summary(self):
    total_income = 0
    total_expense = 0
    user = int(input("what would you like to see:\n1.total income\n2.total expense\n3.balance\n4.All transactions\n(1-4)"))


    with open("python.csv" , "r") as file:
     reader = csv.reader(file)
     for row in reader:
      if not row:
       continue
      amount , category , amt = row[0] , row[1] , int(row[2])
      if (amount == "income"):
        total_income += amt
         
      elif (amount == "expense" ):
        total_expense += amt
     if (user == 1):
      print(f"total income : {total_income}")         
     if (user == 2):
      print(f"total expense : {total_expense}")  
     if user == 3:
      print(f"Current Balance : {total_income - total_expense}")
     if user == 4:
      with open("python.csv","r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row) 
    #  if(user == 3):
       
    #   c = int(input("choose one to view:\n1.How many times each category appears\n2.most and least viewed category\n")       )
    #   if (user == 1):
    #     with open("python.csv" , "r") as file2:
    #      readre = csv.reader(file2)
    #      for row in reader:
    #       category = row[1]
    #       print(f"{}")


userInput = 0
e = Expense_tracker()
while(userInput != 4):
 userInput = int(input("what would you like to do:\n1.Add transaction \n2.View transaction\n3.View summary\n4.Exit\n(1-4)\n"))
 t=transaction()
 
 if(userInput == 1):
  e.add_t()
 elif(userInput == 2):
  e.view_transaction() 
 elif (userInput == 3):
  e.view_summary()     
 elif(userInput == 4):
  print("exited!")