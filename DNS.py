import hashlib

def sign_data(data):
    return hashlib.sha256(data.encode()).hexdigest()
original_domain = input("Enter original domain name:")
signature = sign_data(original_domain)
print("\nGenerated DNS signature:",signature)
recieved_domain = input("\nEnter recieved domain name:")
verify_signature = sign_data(recieved_domain)
if verify_signature==signature:
    print("\nDNSSEC verification successful : Data is authentic")
else:
    print("\nDNSSEC verification failed: data has been modified")