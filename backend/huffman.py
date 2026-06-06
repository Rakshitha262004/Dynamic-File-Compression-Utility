import heapq
import pickle
import struct
import os
from collections import Counter

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def calculate_frequency(text):
    return dict(Counter(text))

def build_huffman_tree(frequency):
    if len(frequency) == 1:
        char, freq = list(frequency.items())[0]
        root = HuffmanNode(None, freq)
        root.left = HuffmanNode(char, freq)
        return root

    heap = [HuffmanNode(char, freq) for char, freq in frequency.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heapq.heappop(heap)

def generate_codes(root):
    codes = {}

    def traverse(node, code):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = code if code else "0"
            return
        traverse(node.left, code + "0")
        traverse(node.right, code + "1")

    traverse(root, "")
    return codes

def compress_text(text):
    frequency = calculate_frequency(text)
    root = build_huffman_tree(frequency)
    codes = generate_codes(root)

    encoded = "".join(codes[ch] for ch in text)

    # Pad to multiple of 8
    extra_padding = 8 - len(encoded) % 8
    if extra_padding == 8:
        extra_padding = 0
    encoded += "0" * extra_padding
    padded_info = format(extra_padding, "08b")
    padded = padded_info + encoded

    # Convert to bytes
    byte_array = bytearray()
    for i in range(0, len(padded), 8):
        byte_array.append(int(padded[i:i+8], 2))

    freq_bytes = pickle.dumps(frequency)
    freq_size = len(freq_bytes)

    compressed = struct.pack(">I", freq_size) + freq_bytes + bytes(byte_array)

    original_size = len(text.encode("utf-8"))
    compressed_size = len(compressed)
    space_saved = round((1 - compressed_size / original_size) * 100, 1)
    ratio = round(original_size / compressed_size, 2)

    # Build codes table for display (sort by frequency desc)
    codes_table = sorted(
        [{"char": repr(k), "code": v, "freq": frequency[k], "bits": len(v)}
         for k, v in codes.items()],
        key=lambda x: -x["freq"]
    )

    # Build frequency table for display
    freq_table = sorted(
        [{"char": repr(k), "count": v}
         for k, v in frequency.items()],
        key=lambda x: -x["count"]
    )

    return {
        "compressed_bytes": list(compressed),
        "original_size": original_size,
        "compressed_size": compressed_size,
        "space_saved": space_saved,
        "ratio": ratio,
        "unique_chars": len(frequency),
        "total_chars": len(text),
        "codes_table": codes_table,
        "freq_table": freq_table,
    }

def decompress_bytes(data: bytes):
    freq_size = struct.unpack(">I", data[:4])[0]
    frequency = pickle.loads(data[4:4 + freq_size])
    compressed_data = data[4 + freq_size:]

    root = build_huffman_tree(frequency)
    codes = generate_codes(root)
    reverse_codes = {v: k for k, v in codes.items()}

    bit_string = "".join(format(b, "08b") for b in compressed_data)

    # Remove padding
    extra_padding = int(bit_string[:8], 2)
    bit_string = bit_string[8:]
    if extra_padding > 0:
        bit_string = bit_string[:-extra_padding]

    current = ""
    decoded = []
    for bit in bit_string:
        current += bit
        if current in reverse_codes:
            decoded.append(reverse_codes[current])
            current = ""

    return "".join(decoded)