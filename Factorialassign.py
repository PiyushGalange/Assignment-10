# Write a program which accepts one number and prints it factorial.

def main():

   
  #  Factorial = 1
  #  for i in range(1, Num+1):
  #      Factorial = Factorial * i
  #  print("Factorial is : ", Factorial)   

    Num = int(input("Enter a number :"))  
    i=1
    Factorial = 1
    while(i <= Num):
        Factorial *=i
        i +=1
    print("Factorial is :",Factorial)



if __name__ == "__main__":
    main()
