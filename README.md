# Text Compression (Run-Length Encoding)

**DSA Focus:** Basic Algorithms, String Manipulation.

## Description
This project implements the **Run-Length Encoding (RLE)** algorithm, a simple form of lossless data compression. It includes functions to compress strings by replacing consecutive repeating characters with a count and the character, as well as decompressing them back to the original string.

## Features
- **Compress**: Converts strings like `AAABBCDDDD` into `3A2B1C4D`.
- **Decompress**: Restores strings like `3A2B1C4D` back to `AAABBCDDDD`.

## Usage
Run the script using Python:

```bash
python rle_compression.py
```

## Example
- **Original:** `AAABBCDDDD`
- **Compressed:** `3A2B1C4D`
- **Decompressed:** `AAABBCDDDD`
