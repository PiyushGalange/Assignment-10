#Write a program which accepts one number and prints all odd number till that number.

def main():
    Num = int(input("Enter a number "))
    
    for i in range(1, Num + 1):
        if(i % 2 != 0):
    
            print(i)


if __name__ == "__main__":
    main()