print("WELCOME TO CASH ATM")
print("Store your cash in a trusted place with cash atm")
Pin=input("Enter Pin") #1234
one="Check balance" #choice
two="Withdraw"#choice
three="Deposit"#choice
print(one)
print(two)
print(three)
print("entered pin")

if Pin == "1234":
  print ( "access granted")
else:
   print("incorrect")

if Pin == "1234":
      print("one.Check balance")
      print("two.Withdraw")
      print("three.Deposit")
      choice=input("Enter choice:") #one #two #three
if choice =="one": #Check balance
     print("Check balance")
elif choice =="two": #Withdraw
          print("Withdraw")
elif choice =="three": #Deposit
            print("Deposit") 
else:
      print("quit")
      


if choice =="one":
   balance=10000
   print(balance)
else:
      print("go back to home")


if choice =="two":
  Amount=float(input("Enter Withdrawal Amount")) 
if Amount <= 0 :
      print("Value error try again")
elif Amount>balance:
      print("Insufficient cash")
else:
      print("Take cash")
      remaining=balance-Amount
      print(remaining)


if choice =="three":
     deposit=int(input("Enter Deposited cash"))
     print("deposit")
     Total=deposit+remaining
     print("Total")
     new_balance=remaining+Total
     print(new_balance,balance)
else:
      print("back")





      
          

      

      
   
