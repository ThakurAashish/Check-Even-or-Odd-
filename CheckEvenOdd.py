num = int(input("ENter a number :"))

# to check Even or ODd
if(num % 2) == 0:
    print("{0} is even".format(num))
else :
    print("{0} is odd".format(num))

next_input = input("DO u want to Re-Enter another num ? (yes/no): ")
if next_input == "No":
    breakpoint
else:
    print("THank You")  