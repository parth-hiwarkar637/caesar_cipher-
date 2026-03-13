shift = 3

def encryption(message): 
    result =""

    for char in message: 
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base + shift) % 26 + base) 
        else : 
            result += char 
    return result
            
            
def decryption(message): 
    result = ''

    for char in message: 
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base - shift) % 26 + base) 
        else : 
            result += char 
    return result



while True: 
    print("\n===Encryption tool ===")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")
    

     
    choice = input("Enter your choice: ")

    if choice == "parth" : 
        print("do you mean by noobparth")
    
  

    if choice == "1": 
        message = input("Enter message: ")
        print("Encrypted message: ", encryption(message))
    elif choice == "2": 
        message = input("Enter your encrypted message:")
        print("Decrypted message: ", decryption(message))
    elif choice == "3" : 
        print("Good bye")
        break
    else : 
        print("INVALID INPUT.PLEASE SELECT 1, 2, or 3.")
