ch = input("Enter a single alphabet character: ").lower()
if len(ch) == 1 and ch.isalpha():
    if ch in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter a valid single alphabet.")
