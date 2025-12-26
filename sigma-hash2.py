from string import ascii_lowercase as letters


def encrypt(text:str, key:int=0) -> str:
    encrypted_text = ""
    l = len(letters)
    if key > l*2 or key < 0:
        print("[-] Invalid key, it should be between 0 and {}.".format(l*2))
    for char in text:
        i = letters.index(char.lower()) if char.lower() in letters else None
        if char.lower() == char and char in letters:
            encrypted_text += letters[i + key if i + key < l else i + key - l]
        elif char.upper() == char and char.lower() in letters:
            encrypted_text += letters[i + key if i + key < l else i + key - l].upper()
        else: encrypted_text += char
    return encrypted_text

def decrypt(text:str, key:int=0) -> str:
    decrypted_text = ""
    l = len(letters)
    for char in text:
        i = letters.index(char.lower()) if char.lower() in letters else None
        if char.lower() == char and char in letters:
            decrypted_text += letters[i - key if i - key >= 0 else i - key + l]
        elif char.upper() == char and char.lower() in letters:
            decrypted_text += letters[i - key if i - key >= 0 else i - key + l].upper()
        else: decrypted_text += char
    return decrypted_text


if __name__ == "__main__":
    while True:
        choose = int(input("""
--------------- hello, how are you? ---------------
Choose an option and type number of it:
    1. Encrypt
    2. Decrypt
    3. Exit
[+]: """))
        if choose == 1:
            text = input("\n[+] Type text to encrypt: ")
            key = int(input("[+] Type key (number): "))
            print(f"\n[-] Encrypted text: {encrypt(text, key)}\n")
        elif choose == 2:
            text = input("\n[+] Type text to decrypt: ")
            key = int(input("[+] Type key (number): "))
            print(f"\n[-] Decrypted text: {decrypt(text, key)}\n")
        elif choose == 3:
            print("\n[-] Exiting...")
            exit(1)
        else:
            print("\n[-] Invalid option, try again.\n")
