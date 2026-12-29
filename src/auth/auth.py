from pwdlib import PasswordHash


hasher = PasswordHash.recommended()
def hash_password(plain_password : str) -> str :
    return hasher.hash(plain_password) 

hashed_pass = hash_password('330141551')
print(hash_password)