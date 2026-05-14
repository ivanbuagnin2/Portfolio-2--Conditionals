# Ivan Frederick N. Buagnin
# Basketball Conditional Program

print("=== Basketball Performance Checker ===")

name = input("Enter your name: ")
points = int(input("Enter your points scored: "))
assists = int(input("Enter your assists: "))
rebounds = int(input("Enter your rebounds: "))

print("\n=== Game Results ===")

# Multiway conditional for points
if points >= 30:
    print("MVP PERFORMANCE!")
elif points >= 20:
    print("Great scoring game!")
elif points >= 10:
    print("Good game!")
else:
    print("Keep practicing your shooting!")

# Simple conditional
if assists >= 10:
    print("Excellent playmaking!")

# If-else conditional
if rebounds >= 10:
    print("Double-digit rebounds!")
else:
    print("Try to grab more rebounds!")

# Expression
total_stats = points + assists + rebounds

print("\nTotal Stats:", total_stats)

# Final conditional
if total_stats >= 50:
    print("Superstar performance!")
else:
    print("Solid basketball game!")

print("\nThanks for using the program,", name + "!")