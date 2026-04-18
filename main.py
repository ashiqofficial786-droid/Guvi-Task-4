#1 Giving the even and odd num for below list

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

even_numbers = []
odd_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)

#2 Find the all the prime num on the list and count 

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime_numbers = [num for num in numbers if is_prime(num)]
prime_count = len(prime_numbers)

print("Prime Numbers:", prime_numbers)
print("Count of Prime Numbers:", prime_count)

#3 Find the Happy num in the given list

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))
    return n == 1

happy_numbers = [num for num in numbers if is_happy(num)]
happy_count = len(happy_numbers)

print("Happy Numbers:", happy_numbers)
print("Count of Happy Numbers:", happy_count)

#4 To find the first and last num of the integer 

num = abs(int(input("Enter an integer: ")))
last_digit = num % 10

while num >= 10:
    num //= 10
first_digit = num

print("Sum:", first_digit + last_digit)


#5 Find all the ways of the given num

ways = []

for c1 in range(11):      # Rs.1 coins
    for c2 in range(6):   # Rs.2 coins
        for c5 in range(3):   # Rs.5 coins
            for c10 in range(2):  # Rs.10 coins
                if c1*1 + c2*2 + c5*5 + c10*10 == 10:
                    ways.append((c1, c2, c5, c10))

print("Total ways:", len(ways))
print("Ways (Rs1, Rs2, Rs5, Rs10):")
for way in ways:
    print(way)



#6 Find the duplicates in the given lists

# Example lists
list1 = [1, 9, 6, 5, 8]
list2 = [3, 1, 2, 5, 7]
list3 = [9, 6, 3 , 6, 8]

# Find duplicates common to all three lists
duplicates = list(set(list1) & set(list2) & set(list3))

print("Duplicates in all three lists:", duplicates)


#7 Non-repeating elements in the given list 

numbers = [4, 5, 1, 2, 0, 4, 1, 2]

first_non_repeating = None

for num in numbers:
    if numbers.count(num) == 1:
        first_non_repeating = num
        break

if first_non_repeating is not None:
    print("First non-repeating element:", first_non_repeating)
else:
    print("No non-repeating element found.")


#8 Find the minimum element in a rated and sorted list 

res = [7, 5, 3, 1, 8, 6,2]

print("Minimum element:", min(res))
