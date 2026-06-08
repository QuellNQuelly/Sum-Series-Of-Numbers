def main():
    count = int(input("How many numbers will be summed? "))

    total = 0

    for i in range(count):
        num = float(input("Enter a number: "))
        total = total + num

    print("Total sum:", total)

main()