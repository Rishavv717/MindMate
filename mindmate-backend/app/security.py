from cryptography.fernet import Fernet
from app.config import SECRET_KEY

key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt(text: str) -> str:
    return cipher.encrypt(text.encode()).decode()

def decrypt(text: str) -> str:
    return cipher.decrypt(text.encode()).decode()