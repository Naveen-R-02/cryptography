import hashlib

target_pass = input("Enter the target password:")
target_hash = hashlib.md5(target_pass.encode()).hexdigest()

pass_list = [
    '123456',
    'password',
    'password123',
    'admin'
]

def crack_hash(target_hash, dictionary):
    for password in dictionary:
        hashed_password = hashlib.md5(password.encode()).hexdigest()

        if hashed_password == target_hash:
            print(f"Password found : {password}")
            return password
        
    print("password not found!")
    return None

crack_hash(target_hash,pass_list)
print(target_hash)