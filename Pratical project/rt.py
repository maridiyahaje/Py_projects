# Generates all 10,000 4-digit combinations (0000 to 9999)
all_combinations = [f"{i:04d}" for i in range(10000)]

# Save them to a text file
with open("combinations.txt", "w") as file:
    for combo in all_combinations:
        file.write(combo + "\n")

print("Generated 10,000 combinations successfully!")