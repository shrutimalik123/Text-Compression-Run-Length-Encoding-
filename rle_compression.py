def compress(data):
    """
    Compresses a string using Run-Length Encoding.
    Example: AAABBCDDDD -> 3A2B1C4D
    """
    if not data:
        return ""

    compressed = []
    count = 1
    # Iterate from the second character to the end
    for i in range(1, len(data)):
        if data[i] == data[i - 1]:
            count += 1
        else:
            compressed.append(f"{count}{data[i - 1]}")
            count = 1
    
    # Append the last group
    compressed.append(f"{count}{data[-1]}")
    
    return "".join(compressed)

def decompress(data):
    """
    Decompresses a Run-Length Encoded string.
    Example: 3A2B1C4D -> AAABBCDDDD
    """
    if not data:
        return ""

    decompressed = []
    i = 0
    n = len(data)
    
    while i < n:
        # Find the number part
        j = i
        while j < n and data[j].isdigit():
            j += 1
        
        # If we didn't find any digits, something is wrong or we are at end (though loop checks < n)
        if i == j:
            # Handle malformed input or just skip non-digits if necessary, 
            # but strictly per spec we expect NumberChar format.
            # For robustness, let's break or skip. 
            # Given the prompt implies valid RLE, we assume valid input.
            break

        count = int(data[i:j])
        
        # The character to repeat is at data[j]
        if j < n:
            char = data[j]
            decompressed.append(char * count)
            # Move index past the character
            i = j + 1
        else:
            # Number at the very end without character?
            break
            
    return "".join(decompressed)

if __name__ == "__main__":
    original = "AAABBCDDDD"
    compressed_expected = "3A2B1C4D"
    
    print(f"Original: {original}")
    
    # Test Compress
    compressed = compress(original)
    print(f"Compress: {compressed}")
    if compressed == compressed_expected:
        print("Compression Test PASS")
    else:
        print(f"Compression Test FAIL (Expected {compressed_expected})")

    # Test Decompress
    decompressed = decompress(compressed)
    print(f"Decompress: {decompressed}")
    if decompressed == original:
        print("Decompression Test PASS")
    else:
        print(f"Decompression Test FAIL (Expected {original})")
