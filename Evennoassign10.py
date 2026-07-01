# Write a program which accept a number from user and prints all even number till that number.

def main():

    Num = int(input("Enter a number : "))
    print("Even numbers are as follows : ")

    
    Even = 0
    for i in range(1, Num + 1):
        if(i % 2 == 0):
            
            print(i)   




if __name__ == "__main__":
    main()