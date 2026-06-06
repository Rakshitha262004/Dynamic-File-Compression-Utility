"""
frequency_counter.py
Calculates the frequency (count) of each character in the text.
Uses a Python dictionary (HashMap) — O(n) time, O(k) space
where n = total characters, k = unique characters.
"""

def calculate_frequency(text: str) -> dict:
    """
    Counts how many times each character appears in the text.
    
    Args:
        text: Input string
        
    Returns:
        Dictionary mapping character → frequency
        Example: {'a': 5, 'b': 2, ' ': 10, ...}
    """
    frequency = {}
    
    for char in text:
        # If character already seen, increment count
        # If not seen, start count at 0 then add 1
        frequency[char] = frequency.get(char, 0) + 1
    
    return frequency


def display_frequency_table(frequency: dict) -> None:
    """
    Prints a formatted frequency table to terminal.
    Sorts by frequency (descending) for readability.
    """
    print("\n" + "="*45)
    print("        CHARACTER FREQUENCY TABLE")
    print("="*45)
    print(f"{'Character':<15} {'Repr':<15} {'Frequency':<10}")
    print("-"*45)
    
    # Sort by frequency descending
    sorted_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    
    for char, freq in sorted_freq:
        # Show readable representation for special characters
        if char == ' ':
            display = "SPACE"
        elif char == '\n':
            display = "NEWLINE"
        elif char == '\t':
            display = "TAB"
        else:
            display = char
        
        print(f"'{display}'  {'':<12} {freq:<10}")
    
    print("="*45)
    print(f"Total unique characters: {len(frequency)}")
    print("="*45 + "\n")