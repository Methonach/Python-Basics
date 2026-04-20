import random
import string


chars = " " + string.punctuation + string.digits + string.ascii_letters
char_list  = list(chars)
key = char_list .copy()
 
random.shuffle(key)

print(f"chars: {char_list }")
print(f"key : {key}")

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for latter in plain_text : 
    index = chars.index(latter)
    cipher_text += key[index]

print(f"original message  : {plain_text}")
print(f"encrypted message: { cipher_text}")
