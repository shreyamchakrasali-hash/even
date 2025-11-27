import sys

if len(sys.argv) > 1:
    numbers = [int(n) for n in sys.argv[1:]]
else:
    print("No numbers provided. Using default list...")
    numbers = [1, 2, 3, 4, 5, 6]  # default list

even_count = sum(1 for n in numbers if n % 2 == 0)
odd_count = len(numbers) - even_count

print("Even Count:", even_count)
print("Odd Count:", odd_count)
