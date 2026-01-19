original_word = input().lower()
guess = input().lower()
original_list = list(original_word) 
min_len = min(len(original_word), len(guess))
pos_correct = 0
letter_correct = 0
guess_list = list(guess)

for i in range(min_len - 1, -1, -1):
    if guess_list[i] == original_list[i]:
        pos_correct += 1
        original_list.pop(i)
        guess_list.pop(i)

for char in guess_list:
    if char in original_list:
        letter_correct += 1
        original_list.remove(char)


print(f"{pos_correct}-{letter_correct}")