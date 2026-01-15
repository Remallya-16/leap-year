def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

if __name__ == "__main__":
    import sys
    year = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter year: "))
    print("Leap Year" if is_leap(year) else "Not Leap Year")
