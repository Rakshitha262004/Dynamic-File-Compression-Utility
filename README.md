# 🗜️ Dynamic File Compression Utility

> A lossless file compression tool built using **Huffman Coding** — 
> demonstrating core DSA concepts: Min-Heap, Binary Tree, Greedy Algorithms, 
> and HashMap.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Algorithm](https://img.shields.io/badge/Algorithm-Huffman%20Coding-green.svg)
![DSA](https://img.shields.io/badge/DSA-Min--Heap%20%7C%20Binary%20Tree-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 📌 Problem Statement

Standard ASCII encoding uses **8 bits per character**, regardless of 
how often that character appears. This wastes space. 

**Huffman Coding** solves this by assigning **shorter codes to frequent 
characters** and longer codes to rare ones — reducing total file size 
without losing any data.

---

## 🧠 DSA Concepts Used

| Concept | Role in Project |
|---|---|
| **HashMap / Dictionary** | Stores character frequencies in O(1) |
| **Min-Heap (Priority Queue)** | Efficiently retrieves lowest-frequency nodes |
| **Binary Tree** | Huffman Tree structure |
| **DFS Tree Traversal** | Generates binary codes for each character |
| **Greedy Algorithm** | Always merges two lowest-frequency nodes |
| **Bit Manipulation** | Packs binary codes into bytes |

---

## ⚙️ Algorithm Explanation

1.Count frequency of each character → HashMap
2.Insert all characters into a Min-Heap (sorted by frequency)
3.While heap size > 1:

  Pop two nodes with lowest frequency
  Merge into one internal node (freq = sum)
  Push merged node back into heap


4.The last node = root of Huffman Tree
5.Traverse tree: Left → '0', Right → '1' → generates unique codes
6.Replace each character with its code → encoded binary string
7.Pack bits into bytes → write compressed .huff file
8.Store frequency table in file header → enables decompression

---

## ✨ Features

- ✅ Real binary compression (not just text encoding)
- ✅ Lossless — decompressed file is byte-for-byte identical to original
- ✅ Compression ratio report
- ✅ Automatic verification after decompression
- ✅ Clean CLI interface
- ✅ Zero external dependencies (Python standard library only)
- ✅ Modular, well-commented code

---

## 📁 Folder Structure

Dynamic-File-Compression-Utility/
├── input_files/          ← Input .txt files
├── compressed_files/     ← Output .huff files
├── decompressed_files/   ← Recovered files
├── src/
│   ├── file_reader.py
│   ├── frequency_counter.py
│   ├── huffman_tree.py
│   ├── encoder.py
│   └── decoder.py
├── outputs/              ← Compression reports
├── images/               ← Screenshots
├── main.py
├── requirements.txt
└── README.md

---

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/Rakshitha262004/Dynamic-File-Compression-Utility.git
cd Dynamic-File-Compression-Utility

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Run demo (auto-creates sample file)
python main.py

# Compress a file
python main.py --compress input_files/sample.txt

# Decompress
python main.py --decompress compressed_files/sample.huff

# Compress + Decompress + Verify
python main.py --both input_files/sample.txt
```

---

## 📊 Sample Output

Original Size     : 487 bytes
Compressed Size   : 312 bytes
Compression Ratio : 1.56:1
Space Saved       : 35.9%
[✓] VERIFICATION PASSED: Decompressed file matches original exactly!

---

## 📸 Screenshots

> *(Add your terminal screenshots here)*

| Frequency Table | Huffman Codes | Compression Report |
|---|---|---|
| ![freq](images/1.png) | ![codes](images/2.png) | ![report](images/3.png) |
| ![freq](images/4.png) | ![codes](images/5.png) | ![report](images/6.png) |

---

## Drive Demo Video
link : https://drive.google.com/file/d/1wBwApSBqebYufFGKXFISdmnsJDdUcE_-/view?usp=sharing

---

## 🎯 Learning Outcomes

After building this project, you will understand:
- How Huffman Coding achieves lossless compression
- Why Min-Heap is used instead of a sorted list
- How binary trees represent prefix-free codes
- How bit manipulation enables real file compression
- How to design a modular Python project

---

## 👤 Author

**Rakshitha A S**  
B.E. Cybersecurity | ACS College of Engineering, Bengaluru  
GitHub: [@Rakshitha262004](https://github.com/Rakshitha262004)

---

## 📄 License

MIT License — free to use and modify.
