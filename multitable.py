# Write a program which accepts one number and print multiplication table of that number.

#def main():

#    print("Enter the number :")
 #   Num = int(input())
  #  print("Table is as follows :")
   # for i in range(1, 11):
    #    Table = Num * i
#        print(Table)

#if __name__ == "__main__":
#    main()


print("Enter the number of which Table you want")

Num = int(input())

print("Table is as follows :")
i=1
while(i <= 10):
    Table = Num * i
    print(Table)
    i = i + 1

    
