import secrets
import string

def gerador_senha(
    length: int = 18, usa_num: bool = True, usa_symbol: bool = True) -> str:
    chars = string.ascii_letters
    if usa_num:
        chars += string.digits
    if usa_symbol:
        chars += string.punctuation
    return "".join(secrets.choice(chars) for _ in range(length))