"""
file_reader.py
Handles reading input text files safely.
"""

import os

def read_file(filepath: str) -> str:
    """
    Reads a text file and returns its content as a string.
    
    Args:
        filepath: Path to the input text file
        
    Returns:
        Content of the file as a string
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file is empty
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"[ERROR] File not found: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if len(content) == 0:
        raise ValueError(f"[ERROR] File is empty: {filepath}")
    
    print(f"[INFO] File read successfully: {filepath}")
    print(f"[INFO] Total characters: {len(content)}")
    print(f"[INFO] File size: {os.path.getsize(filepath)} bytes")
    
    return content


def get_file_size(filepath: str) -> int:
    """Returns file size in bytes."""
    return os.path.getsize(filepath)