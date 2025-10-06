# FizzBuzz program from 1 to 100

start = input("Enter start (leave blank for 1): ")
end = input("Enter end (leave blank for 100): ")

# Use defaults if input is empty
start = int(start) if start else 1
end = int(end) if end else 100

for number in range(start, end + 1):
    if number % 15 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)