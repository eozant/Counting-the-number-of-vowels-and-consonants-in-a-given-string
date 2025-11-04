vowels = 0
consonants = 0

input_string = "Python Programming"

vowel_list = "aeiouAEIOU"

for char in input_string:
    
    
    if char.isalpha():
        if char in vowel_list:
            vowels += 1
        else:
            consonants += 1

print(f"The given string is: {input_string}")
print(f"Number of vowels: {vowels}")
print(f"Number of consonants: {consonants}")