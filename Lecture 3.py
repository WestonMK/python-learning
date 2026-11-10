# Unit 1 Excersise 1
for num in range(1, 10): 
    print(num)
    if num > 4:
        break
# Excersise 2
numbers = [3, 7, 9, 2, 11, 4, 13]
for i in numbers:
    if i %2 == 0:
        print(f"Found first even number: {i}")
        break
# Excersise 3
correct_password = "secure123"
for i in range(3): 
    password = input("Enter Password:")
    if correct_password == password:
        print("Correct Password")
        break
    

        # Exercise 1 Unit 2
    for i in range(6):
        if i == 3:
            continue
        print(i)

    score = [85, -5, 92, 150, 78, 45, 200]
    t = 0
    c = 0
    for scores in score:
        if scores < 0 or scores > 100: 
            continue
        t += scores
        c += 1
        average = t / c
print(f"Average of valid scores: {average:.1f}")
# Excercise 2
n = [1, 2, -3, 4, 5]
for num in n: 
    if num < 0:
        print(f"Negative Found: {num}")
        break
else:
    print("All numbers are positive.")

word = "rhythm"
for i in range(0, len(word)):
    if word[i] in 'aeiouAEIOU': 
        print("Vowel found:", {word[i]})
        break
else:
    print("Vowel not found")
# Excersise 3
data = [10, -5, 20, 90, 30, -15, 40]
zero_found = False
total = 0
i = 0
while i < len(data) and not zero_found:
    value = data[i]
    if value == 0:
        zero_found = True
    elif value > 0:
        total += value
        print(f"Added {data[i]}, total: {total}")
    i += 1
if not zero_found:
    print("Processed all items.")
print(f"Final total: {total}")

    
