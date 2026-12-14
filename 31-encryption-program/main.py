import random
import string

characters = list(" " + string.punctuation + string.digits + string.ascii_letters)
key = characters.copy()
random.shuffle(key)

plain_text = input("Enter a message to encrypt: ")
encryption_map = dict(zip(characters, key))
cipher_text = "".join(
    encryption_map.get(character, character) for character in plain_text
)

print(f"original message: {plain_text}")
print(f"encrypted message: {cipher_text}")
