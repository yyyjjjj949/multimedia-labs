import collections
import sys
from decimal import Decimal, getcontext

getcontext().prec = 100


class ArithmeticCoding:
    def __init__(self):
        self.prob_table = {}
        self.range_table = {}

    def fit(self, data_list):
        total = len(data_list)
        if total == 0:
            return
        counts = collections.Counter(data_list)
        self.prob_table = {k: Decimal(v) / Decimal(total) for k, v in counts.items()}
        sorted_symbols = sorted(list(self.prob_table.keys()))
        current_low = Decimal('0.0')
        for symbol in sorted_symbols:
            high = current_low + self.prob_table[symbol]
            self.range_table[symbol] = (current_low, high)
            current_low = high

    def encode(self, sequence):
        low = Decimal('0.0')
        high = Decimal('1.0')
        for symbol in sequence:
            sym_low, sym_high = self.range_table[symbol]
            current_range = high - low
            high = low + current_range * sym_high
            low = low + current_range * sym_low
        return low, low, high


def decimal_to_binary_fraction(decimal_val, min_val, max_val):
    binary_str = "0."
    current_lower = Decimal('0.0')
    current_upper = Decimal('1.0')
    bit_weight = Decimal('0.5')
    while not (min_val <= current_lower < max_val and current_upper <= max_val):
        if current_lower + bit_weight < max_val:
            current_lower += bit_weight
            binary_str += "1"
        else:
            current_upper -= bit_weight
            binary_str += "0"
        bit_weight /= 2
        if len(binary_str) > 500:
            break
    return binary_str


if __name__ == "__main__":
    file_path = "example2.txt"

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        sys.exit(1)

    if not content:
        print("File is empty.")
        sys.exit(0)

    input_sequence = list(content)

    coder = ArithmeticCoding()
    coder.fit(input_sequence)
    final_dec, low_bound, high_bound = coder.encode(input_sequence)
    bin_stream = decimal_to_binary_fraction(final_dec, low_bound, high_bound)

    print(f"Dec: {final_dec}")
    print(f"Bin: {bin_stream}")