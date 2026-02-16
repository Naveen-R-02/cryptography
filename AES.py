from Crypto.Cipher import AES 
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad,unpad

def encrypt_AES(key,plaintext):
    cipher = AES.new(key,AES.MODE_CBC)
    cipher_text = cipher.encrypt(pad(plaintext.encode(),AES.block_size))
    return cipher_text,cipher.iv

def decrypt_AES(key,cipher_text,iv):
    cipher = AES.new(key,AES.MODE_CBC,iv=iv)
    plaintext = unpad(cipher.decrypt(cipher_text),AES.block_size)
    return plaintext.decode()

key = get_random_bytes(16)
plain_text = input("Enter plaintext:")
cipher_text,iv = encrypt_AES(key,plain_text)
decrypted_text = decrypt_AES(key,cipher_text,iv)

print("Plaintext:",plain_text)
print("CipherText:",cipher_text)
print("Decrypted text:",decrypted_text)