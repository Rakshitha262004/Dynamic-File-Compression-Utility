"""
decoder.py
Handles decompression:
1. Read compressed .huff file
2. Extract frequency table
3. Rebuild Huffman Tree
4. Decode binary data back to text
5. Save recovered file
"""

import pickle
import struct
import os

from src.huffman_tree import build_huffman_tree, generate_codes


def remove_padding(padded_encoded_text: str) -> str:
    """
    Removes the padding that was added during compression.
    
    First 8 bits tell us how many padding zeros were added at the end.
    
    Args:
        padded_encoded_text: Binary string with padding info at start
        
    Returns:
        Clean binary string without padding
    """
    # First 8 bits = padding info
    padded_info = padded_encoded_text[:8]
    extra_padding = int(padded_info, 2)
    
    # Remove padding info from start and padding zeros from end
    encoded_text = padded_encoded_text[8:]
    
    if extra_padding > 0:
        encoded_text = encoded_text[:-extra_padding]
    
    return encoded_text


def decode_text(encoded_text: str, codes: dict) -> str:
    """
    Decodes binary string back to original text using Huffman codes.
    
    Creates a reverse mapping: binary_code → character
    Then scans the binary string, building code bit by bit until match.
    
    Args:
        encoded_text: Binary string
        codes: Huffman codes {char: binary_code}
        
    Returns:
        Decoded original text
    """
    # Reverse the codes dictionary: code → char
    reverse_codes = {code: char for char, code in codes.items()}
    
    current_code = ""
    decoded_text = ""
    
    for bit in encoded_text:
        current_code += bit
        
        # Check if current accumulated bits match any code
        if current_code in reverse_codes:
            decoded_text += reverse_codes[current_code]
            current_code = ""  # Reset for next character
    
    return decoded_text


def decompress(compressed_filepath: str, 
               output_dir: str = "decompressed_files") -> str:
    """
    Main decompression function.
    
    Args:
        compressed_filepath: Path to .huff file
        output_dir: Where to save recovered file
        
    Returns:
        Path to the decompressed output file
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate output filename
    filename = os.path.basename(compressed_filepath)
    name_without_ext = os.path.splitext(filename)[0]
    output_filepath = os.path.join(output_dir, name_without_ext + "_recovered.txt")
    
    with open(compressed_filepath, 'rb') as f:
        # Step 1: Read frequency table size (first 4 bytes)
        freq_size_bytes = f.read(4)
        freq_size = struct.unpack('>I', freq_size_bytes)[0]
        
        # Step 2: Read and deserialize frequency table
        freq_bytes = f.read(freq_size)
        frequency = pickle.loads(freq_bytes)
        
        # Step 3: Read compressed binary data
        compressed_data = f.read()
    
    print(f"[INFO] Frequency table recovered. Unique chars: {len(frequency)}")
    
    # Step 4: Rebuild Huffman Tree from frequency table
    root = build_huffman_tree(frequency)
    codes = generate_codes(root)
    
    # Step 5: Convert bytes back to binary string
    bit_string = ""
    for byte in compressed_data:
        bit_string += format(byte, '08b')
    
    # Step 6: Remove padding
    encoded_text = remove_padding(bit_string)
    
    # Step 7: Decode binary string to text
    decoded_text = decode_text(encoded_text, codes)
    
    # Step 8: Save recovered file
    with open(output_filepath, 'w', encoding='utf-8') as f:
        f.write(decoded_text)
    
    print(f"[INFO] Decompressed file saved: {output_filepath}")
    return output_filepath