a= input("char: ")
print("Vowel" if a.lower() in "aeiou" else "invalid" if not a.isalpha() else "Consonant")