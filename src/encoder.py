"""
encoder.py
Handles the actual compression:
1. Encode text to binary string using Huffman codes
2. Pad binary string to make it byte-aligned
3. Pack bits into bytes
4. Save compressed file with frequency table (for decompression)
"""

import pickle
import struct
import os


def encode_text(text: str, codes: dict) -> str:
    """
    Replaces each character in text with its Huffman binary code.
    
    Args:
        text: Original text string
        codes: Huffman code dictionary {char: binary_string}
        
    Returns:
        Long binary string like "1100100110011..."
    """
    encoded = ""
    for char in text:
        encoded += codes[char]
    return encoded


def pad_encoded_text(encoded_text: str) -> str:
    """
    Pads the binary string so its length is a multiple of 8.
    This is necessary because we store data in bytes (8 bits).
    
    Padding format:
    - We add '0's at the end
    - We store the padding amount in the first 8 bits
    
    Args:
        encoded_text: Binary string
        
    Returns:
        Padded binary string with padding info prepended
    """
    # Calculate how many 0s we need to add
    extra_padding = 8 - len(encoded_text) % 8
    if extra_padding == 8:
        extra_padding = 0
    
    # Add padding zeros
    encoded_text += '0' * extra_padding
    
    # Store padding amount as 8-bit binary at the start
    padded_info = format(extra_padding, '08b')
    
    return padded_info + encoded_text


def get_byte_array(padded_encoded_text: str) -> bytearray:
    """
    Converts the padded binary string into an array of bytes.
    
    Takes every 8 characters of the binary string and
    converts them to an integer (0-255), then stores as byte.
    
    Args:
        padded_encoded_text: Padded binary string
        
    Returns:
        bytearray ready to write to file
    """
    b = bytearray()
    
    # Process 8 bits at a time
    for i in range(0, len(padded_encoded_text), 8):
        byte = padded_encoded_text[i:i+8]
        b.append(int(byte, 2))  # Convert binary string to integer
    
    return b


def compress(input_filepath: str, 
             codes: dict, 
             frequency: dict,
             output_dir: str = "compressed_files") -> str:
    """
    Main compression function.
    
    Saves the compressed file with:
    - Frequency table (pickled) — needed for decompression
    - Compressed binary data
    
    File format:
    [4 bytes: freq_table_size][freq_table_bytes][compressed_data]
    
    Args:
        input_filepath: Path to original text file
        codes: Huffman codes dictionary
        frequency: Character frequency dictionary
        output_dir: Where to save compressed file
        
    Returns:
        Path to the compressed output file
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate output filename
    filename = os.path.basename(input_filepath)
    name_without_ext = os.path.splitext(filename)[0]
    output_filepath = os.path.join(output_dir, name_without_ext + ".huff")
    
    # Step 1: Read original file
    with open(input_filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Step 2: Encode text to binary string
    encoded_text = encode_text(text, codes)
    
    # Step 3: Pad binary string
    padded_text = pad_encoded_text(encoded_text)
    
    # Step 4: Convert to byte array
    byte_array = get_byte_array(padded_text)
    
    # Step 5: Serialize frequency table using pickle
    freq_bytes = pickle.dumps(frequency)
    freq_size = len(freq_bytes)
    
    # Step 6: Write to compressed file
    with open(output_filepath, 'wb') as f:
        # Write size of frequency table (4 bytes, big-endian)
        f.write(struct.pack('>I', freq_size))
        # Write frequency table bytes
        f.write(freq_bytes)
        # Write compressed data
        f.write(bytes(byte_array))
    
    print(f"[INFO] Compressed file saved: {output_filepath}")
    return output_filepath