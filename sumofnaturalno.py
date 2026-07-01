# Write a program which accepts one number from user and prints sum of first N natural numbers.

def main():
    print("Enter the positive number : ")
    No = int(input())

    if No < 1:
        print("Enter positive number :")
    Addition=0
    for i in range(1, No + 1):
        Addition = Addition + i
    print(Addition)    



if __name__ == "__main__":
    main()