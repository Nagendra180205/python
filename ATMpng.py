import time 
password=1234
Balance=25000
print("welcome to Our ATM")
print("insert your card")
card=int(input("press 1.yes\n 2.no"))
if card==1:
    print("select the langage")
    print("press 1.English\n 2.Kannada\n 3.Telugu")
    lang=int(input())
    if lang==1:
        print("print Enter your pin")
        pin=int(input())
        if pin==password:
            print("select the option")
            print("1.Balance enq 2.Withdraw")   
            opt=int(input())            
            if opt==1:
                print("your available balance is",Balance)                
            elif opt==2:
                print("Enter the amount")             
                amt=int(input())
   
                print("your transaction processing")
                time.sleep(4)
                print("please collect your cash")
                time.sleep(3)
                print("Do you want check the balance")
                print("1.yes 2.no")
                choice=int(input())
                if choice==1:
                    print("Your available is ", Balance-amt)
                    print("Thank you for visit again")
                else:
                    print("Thank you visit again")
            else:
                print("wrong option")
        elif amt%100!=0:
            print('Enter amount only in 100s')
        else:
            print('Insufficient amount')
            print('Enter again')
    else:
        print('chech the option')





# a = int(input("1.Enter cash "))
# b = int(input("2.Enter cash "))
# print("only cash is available 500 notes and 100 notes" )
# w = int(chr("choice your"))
# print("1.Continue 2.Exit")
# choice=int(input())
# if choice==1:
#     N = int(input())
#     print("Enter the amount")
# elif choice==2:
#     print("Thank you")
# else:
#     ("Thank you")


               
                      
               