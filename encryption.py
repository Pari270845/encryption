import random
import string

chars = string.whitespace + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)

key = chars.copy()
random.shuffle(key)

print("Encryption Key:", ' '.join(key))



#ENCRYPT
text = input("Enter a message to encrypt:")
cipher = ""

for letter in text:
    index = chars.index(letter)
    cipher += key[index]

  
print(f"Encrypted Message: {cipher}")    


#DECRYPT
cipher_input = input("Enter a message to decrypt:")
decrypted_text = ""

for letter in cipher_input:
    index = key.index(letter)
    decrypted_text += chars[index]

 

print(f"Decrypted Message: {decrypted_text}")    
