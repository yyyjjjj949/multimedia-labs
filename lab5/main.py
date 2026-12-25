import sys
import os
import heapq
from collections import Counter

sys.setrecursionlimit(1000000)


class Node(object):
    def __init__(self, value=None, char=None, left=None, right=None):
        self.value = value
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.value < other.value


class Huffman:
    def __init__(self):
        self.ec_dict = {}

    def build_tree(self, count_dict):
        heap = [Node(value=v, char=k) for k, v in count_dict.items()]
        heapq.heapify(heap)

        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            merged = Node(value=left.value + right.value, left=left, right=right)
            heapq.heappush(heap, merged)
        return heap[0]

    def generate_codes(self, node, current_code=""):
        if node is None:
            return
        if node.char is not None:
            self.ec_dict[node.char] = current_code
            return
        self.generate_codes(node.left, current_code + "0")
        self.generate_codes(node.right, current_code + "1")

    def encodefile(self, inputfile):
        print(f"Processing: {inputfile}")
        with open(inputfile, "rb") as f:
            content = f.read()

        count_dict = Counter(content)
        root = self.build_tree(count_dict)
        self.generate_codes(root)

        bit_string = "".join(self.ec_dict[byte] for byte in content)

        str_output_file = inputfile.split('.')[0] + "_bits_str.txt"
        with open(str_output_file, 'w', encoding='utf-8') as f_str:
            f_str.write(bit_string)
        print(f"String-format bits saved as: {str_output_file}")

        huff_output_file = inputfile.split('.')[0] + "_compressed.huffman"
        with open(huff_output_file, 'wb') as o:
            filename = os.path.basename(inputfile).encode('utf-8')
            o.write(int.to_bytes(len(filename), 1, byteorder='big'))
            o.write(filename)
            o.write(int.to_bytes(len(self.ec_dict), 2, byteorder='big'))
            for char, freq in count_dict.items():
                o.write(int.to_bytes(char, 1, byteorder='big'))
                o.write(int.to_bytes(freq, 4, byteorder='big'))

            padding = (8 - len(bit_string) % 8) % 8
            temp_bit_string = bit_string + ("0" * padding)
            o.write(int.to_bytes(padding, 1, byteorder='big'))

            b_arr = bytearray()
            for i in range(0, len(temp_bit_string), 8):
                byte = int(temp_bit_string[i:i + 8], 2)
                b_arr.append(byte)
            o.write(b_arr)
        print(f"Standard compressed file saved as: {huff_output_file}")

    def decodefile(self, inputfile):
        print(f"Decoding: {inputfile}")
        with open(inputfile, 'rb') as f:
            fname_len = int.from_bytes(f.read(1), byteorder='big')
            original_fname = f.read(fname_len).decode('utf-8')
            node_count = int.from_bytes(f.read(2), byteorder='big')
            count_dict = {}
            for _ in range(node_count):
                char = int.from_bytes(f.read(1), byteorder='big')
                freq = int.from_bytes(f.read(4), byteorder='big')
                count_dict[char] = freq

            root = self.build_tree(count_dict)
            padding = int.from_bytes(f.read(1), byteorder='big')
            data = f.read()
            bit_string = "".join(bin(byte)[2:].zfill(8) for byte in data)
            if padding > 0:
                bit_string = bit_string[:-padding]

            output_file = "decoded_" + original_fname
            decoded_bytes = bytearray()
            curr = root
            for bit in bit_string:
                curr = curr.left if bit == '0' else curr.right
                if curr.char is not None:
                    decoded_bytes.append(curr.char)
                    curr = root

            with open(output_file, 'wb') as o:
                o.write(decoded_bytes)
        print(f"Decompressed file saved as: {output_file}")


if __name__ == '__main__':
    h = Huffman()
    choice = input("1: Compress, 2: Decompress\nInput: ")
    path = input("File Path: ")
    if choice == '1':
        h.encodefile(path)
    else:
        h.decodefile(path)