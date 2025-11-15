def encrypt(text, key):
    encrypted_text = []
    for char in text:
        encrypted_char = chr(ord(char) + key)
        encrypted_text.append(encrypted_char)
    return ''.join(encrypted_text)

def decrypt(ciphertext, key):
    decrypted_text = []
    for char in ciphertext:
        decrypted_char = chr(ord(char) - key)
        decrypted_text.append(decrypted_char)
    return ''.join(decrypted_text)

def main():
    user_input = input("Enter a sentence or text: ")
    operation = input("Do you want to encrypt or decrypt? (e/d): ").lower()
    
    if operation == 'e':
        key = int(input("Enter the encryption key (an integer): "))
        encrypted_result = encrypt(user_input, key)
        print("Encrypted text:", encrypted_result)
    elif operation == 'd':
        ciphertext = input("Enter the ciphertext: ")
        key = int(input("Enter the decryption key (an integer): "))
        decrypted_result = decrypt(ciphertext, key)
        print("Decrypted text:", decrypted_result)
    else:
        print("Invalid operation choice. Please enter 'e' for encryption or 'd' for decryption.")

if __name__ == "__main__":
    main()
