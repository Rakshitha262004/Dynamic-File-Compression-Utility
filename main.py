"""
main.py
Command-line interface for the Dynamic File Compression Utility.

Usage:
  python main.py --compress input_files/sample.txt
  python main.py --decompress compressed_files/sample.huff
  python main.py --both input_files/sample.txt
"""

import argparse
import os
import sys

from src.file_reader import read_file, get_file_size
from src.frequency_counter import calculate_frequency, display_frequency_table
from src.huffman_tree import build_huffman_tree, generate_codes, display_huffman_codes
from src.encoder import compress
from src.decoder import decompress


def calculate_compression_ratio(original_path: str, 
                                  compressed_path: str) -> None:
    """
    Calculates and displays the compression statistics.
    Also saves a report to outputs/ folder.
    """
    original_size = get_file_size(original_path)
    compressed_size = get_file_size(compressed_path)
    
    ratio = original_size / compressed_size if compressed_size > 0 else 0
    space_saved = ((original_size - compressed_size) / original_size) * 100
    
    report = f"""
{'='*50}
        COMPRESSION REPORT
{'='*50}
Original File     : {original_path}
Compressed File   : {compressed_path}
{'='*50}
Original Size     : {original_size:,} bytes ({original_size/1024:.2f} KB)
Compressed Size   : {compressed_size:,} bytes ({compressed_size/1024:.2f} KB)
Compression Ratio : {ratio:.2f}:1
Space Saved       : {space_saved:.1f}%
{'='*50}
"""
    print(report)
    
    # Save report to file
    os.makedirs("outputs", exist_ok=True)
    report_path = "outputs/compression_report.txt"
    with open(report_path, 'w') as f:
        f.write(report)
    print(f"[INFO] Report saved to {report_path}")


def verify_decompression(original_path: str, 
                          decompressed_path: str) -> bool:
    """
    Verifies that decompressed file matches original exactly.
    This proves lossless compression.
    """
    with open(original_path, 'r', encoding='utf-8') as f:
        original = f.read()
    
    with open(decompressed_path, 'r', encoding='utf-8') as f:
        recovered = f.read()
    
    if original == recovered:
        print("\n[✓] VERIFICATION PASSED: Decompressed file matches original exactly!")
        print("[✓] Compression is 100% lossless.\n")
        return True
    else:
        print("\n[✗] VERIFICATION FAILED: Files do not match!")
        return False


def run_compression(input_filepath: str) -> str:
    """Runs the full compression pipeline."""
    print("\n" + "="*50)
    print("       STARTING COMPRESSION")
    print("="*50)
    
    # Step 1: Read file
    text = read_file(input_filepath)
    
    # Step 2: Calculate frequency
    frequency = calculate_frequency(text)
    display_frequency_table(frequency)
    
    # Step 3: Build Huffman Tree
    root = build_huffman_tree(frequency)
    
    # Step 4: Generate codes
    codes = generate_codes(root)
    display_huffman_codes(codes)
    
    # Step 5: Compress
    compressed_path = compress(input_filepath, codes, frequency)
    
    # Step 6: Show stats
    calculate_compression_ratio(input_filepath, compressed_path)
    
    return compressed_path


def run_decompression(compressed_filepath: str, 
                       original_filepath: str = None) -> str:
    """Runs the full decompression pipeline."""
    print("\n" + "="*50)
    print("       STARTING DECOMPRESSION")
    print("="*50)
    
    decompressed_path = decompress(compressed_filepath)
    
    # Verify if original path provided
    if original_filepath and os.path.exists(original_filepath):
        verify_decompression(original_filepath, decompressed_path)
    
    return decompressed_path


def main():
    parser = argparse.ArgumentParser(
        description="Dynamic File Compression Utility using Huffman Coding",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Examples:
  python main.py --compress input_files/sample.txt
  python main.py --decompress compressed_files/sample.huff
  python main.py --both input_files/sample.txt
        """
    )
    
    parser.add_argument(
        '--compress', 
        metavar='FILE',
        help='Path to text file to compress'
    )
    parser.add_argument(
        '--decompress', 
        metavar='FILE',
        help='Path to .huff file to decompress'
    )
    parser.add_argument(
        '--both', 
        metavar='FILE',
        help='Compress a file AND immediately decompress to verify'
    )
    
    args = parser.parse_args()
    
    if args.compress:
        run_compression(args.compress)
    
    elif args.decompress:
        run_decompression(args.decompress)
    
    elif args.both:
        compressed_path = run_compression(args.both)
        run_decompression(compressed_path, args.both)
    
    else:
        parser.print_help()
        print("\n[INFO] No arguments provided. Running demo with sample file...\n")
        
        # Create a sample file if it doesn't exist
        os.makedirs("input_files", exist_ok=True)
        sample_path = "input_files/sample.txt"
        
        if not os.path.exists(sample_path):
            sample_text = """Huffman coding is a lossless data compression algorithm.
The algorithm assigns shorter binary codes to more frequent characters.
This reduces the total number of bits needed to represent the data.
It was developed by David A. Huffman in 1952 while he was a student at MIT.
The algorithm uses a binary tree called the Huffman Tree.
Characters with higher frequency are placed closer to the root of the tree.
This ensures they have shorter codes, saving more space overall.
Data structures used: Min-Heap, Binary Tree, and HashMap.
"""
            with open(sample_path, 'w') as f:
                f.write(sample_text)
            print(f"[INFO] Sample file created: {sample_path}")
        
        compressed_path = run_compression(sample_path)
        run_decompression(compressed_path, sample_path)


if __name__ == "__main__":
    main()