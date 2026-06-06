"""
huffman_tree.py
Implements the Huffman Tree using:
- Node class (Binary Tree node)
- Min-Heap via Python's heapq module
- Greedy tree construction algorithm
"""

import heapq


class HuffmanNode:
    """
    Represents a single node in the Huffman Tree.
    
    Each node stores:
    - char: The character (None for internal nodes)
    - freq: Frequency of the character
    - left/right: Child nodes
    """
    
    def __init__(self, char: str, freq: int):
        self.char = char      # Character (leaf nodes only)
        self.freq = freq      # Frequency / priority
        self.left = None      # Left child (represents bit '0')
        self.right = None     # Right child (represents bit '1')
    
    # heapq needs to compare nodes — we compare by frequency
    def __lt__(self, other):
        return self.freq < other.freq
    
    def __eq__(self, other):
        return self.freq == other.freq
    
    def __repr__(self):
        return f"HuffmanNode(char={self.char!r}, freq={self.freq})"


def build_huffman_tree(frequency: dict) -> HuffmanNode:
    """
    Builds the Huffman Tree using a min-heap.
    
    Algorithm (Greedy):
    1. Create one leaf node for each character
    2. Insert all nodes into a min-heap
    3. While heap has more than 1 node:
       a. Pop two nodes with lowest frequency
       b. Create a new internal node with their sum
       c. Push the internal node back into heap
    4. The last remaining node is the root
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    
    Args:
        frequency: Dictionary of char → frequency
        
    Returns:
        Root node of the Huffman Tree
    """
    
    # Edge case: only one unique character
    if len(frequency) == 1:
        char, freq = list(frequency.items())[0]
        root = HuffmanNode(None, freq)
        root.left = HuffmanNode(char, freq)
        return root
    
    # Step 1: Create leaf nodes and build min-heap
    min_heap = []
    for char, freq in frequency.items():
        node = HuffmanNode(char, freq)
        heapq.heappush(min_heap, node)
    
    print(f"[INFO] Min-heap built with {len(min_heap)} nodes")
    
    # Step 2: Build tree by merging two minimum nodes
    while len(min_heap) > 1:
        # Pop two nodes with smallest frequencies
        left = heapq.heappop(min_heap)   # smallest
        right = heapq.heappop(min_heap)  # second smallest
        
        # Create internal node (no character, freq = sum)
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        
        # Push merged node back into heap
        heapq.heappush(min_heap, merged)
    
    # The last remaining node is the root
    root = heapq.heappop(min_heap)
    print(f"[INFO] Huffman Tree built successfully. Root frequency: {root.freq}")
    
    return root


def generate_codes(root: HuffmanNode) -> dict:
    """
    Traverses the Huffman Tree to generate binary codes.
    
    Left edge  → append '0'
    Right edge → append '1'
    
    Uses recursive DFS traversal.
    
    Args:
        root: Root node of the Huffman Tree
        
    Returns:
        Dictionary mapping character → binary code string
        Example: {'a': '11', 'b': '001', ' ': '01'}
    """
    codes = {}
    
    def _traverse(node, current_code):
        # Base case: leaf node (has a character)
        if node is None:
            return
        
        if node.char is not None:
            # Leaf node — store the code
            codes[node.char] = current_code if current_code else '0'
            return
        
        # Recursive case: go left (add '0') and right (add '1')
        _traverse(node.left, current_code + '0')
        _traverse(node.right, current_code + '1')
    
    _traverse(root, '')
    return codes


def display_huffman_codes(codes: dict) -> None:
    """Prints the Huffman codes in a formatted table."""
    print("\n" + "="*50)
    print("           HUFFMAN CODES GENERATED")
    print("="*50)
    print(f"{'Character':<15} {'Binary Code':<20} {'Code Length'}")
    print("-"*50)
    
    # Sort by code length (shortest first)
    sorted_codes = sorted(codes.items(), key=lambda x: len(x[1]))
    
    for char, code in sorted_codes:
        if char == ' ':
            display = "SPACE"
        elif char == '\n':
            display = "NEWLINE"
        elif char == '\t':
            display = "TAB"
        else:
            display = char
        
        print(f"'{display}'  {'':<12} {code:<20} {len(code)} bits")
    
    print("="*50 + "\n")