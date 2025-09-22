def substitution_cipher(text, cipher_dict, encode=True):
    """
    Encodes or decodes a string using a substitution cipher dictionary.

    Args:
        text (str): The input string to encode or decode.
        cipher_dict (dict): Dictionary mapping original chars to substituted chars.
        encode (bool): If True, encode; if False, decode.

    Returns:
        str: The encoded or decoded string.
    """
    if not encode:
        # Reverse the cipher dictionary for decoding
        cipher_dict = {v: k for k, v in cipher_dict.items()}
    # Convert text to uppercase for substitution
    text = text.upper()
    return ''.join(cipher_dict.get(char, char) for char in text)

# Example usage:
if __name__ == "__main__":
    # Expanded cipher for HMNUWLCEOD = ANXLSGWDFE
    cipher = {
        'H': 'A',
        'N': 'M',
        'X': 'N',
        'L': 'U',
        'S': 'W',
        'G': 'L',
        'W': 'C',
        'D': 'E',
        'R': 'O',
        'J': 'P',
        'M': 'G',
        'U': 'I',
        'B': 'D',
        'Q': 'S',
        'Y': 'Y',
        'T': 'T',
        'R': 'V',
        'A': 'H',
        'O': 'R',
        'F': 'O',
        'C': 'B',
        'R': 'O',
        'R': 'V',
        'V': 'Z',
        'Z': 'Q',
        'I': 'J',
        'E': 'F',
        'Z': 'Q',
        'P': 'X',                
    }
    first_letters = ''.join(cipher.keys())
    second_letters = ''.join(cipher.values())
    print("First letters:", first_letters)
    print("Second letters:", second_letters)
    original = "fetch"
    encoded = substitution_cipher(original, cipher, encode=True)
    decoded = substitution_cipher(encoded, cipher, encode=False)
    #print(encoded)  # Output: Encoded string
    print(decoded)
    print(original)  # Output: Decoded stringr, encode=False)