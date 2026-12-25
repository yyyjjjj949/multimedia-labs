class BMP24To8Converter:
    def __init__(self, input_path):
        with open(input_path, 'rb') as f:
            self.data = f.read()

        # 解析文件头和信息头
        self.width = int.from_bytes(self.data[18:22], 'little')
        self.height = int.from_bytes(self.data[22:26], 'little')
        self.offset = int.from_bytes(self.data[10:14], 'little')

    def process(self, output_path):
        # 计算每行字节数（需4字节对齐）
        row_size_24 = (24 * self.width + 31) // 32 * 4
        row_size_8 = (8 * self.width + 31) // 32 * 4

        # 生成256级灰度调色板 (每个条目4字节：B, G, R, Reserved)
        palette = bytearray()
        for i in range(256):
            palette += bytes([i, i, i, 0])

        # 转换像素数据
        new_pixels = bytearray()
        for y in range(abs(self.height)):
            row_start = self.offset + y * row_size_24
            new_row = bytearray()
            for x in range(self.width):
                pos = row_start + x * 3
                b, g, r = self.data[pos], self.data[pos + 1], self.data[pos + 2]
                # 心理学灰度公式
                gray = int(0.299 * r + 0.587 * g + 0.114 * b)
                new_row.append(gray)

            # 行对齐补零
            while len(new_row) < row_size_8:
                new_row.append(0)
            new_pixels += new_row

        # 构建新文件头
        new_offset = 14 + 40 + len(palette)
        file_size = new_offset + len(new_pixels)

        header = (
                b'BM' +
                file_size.to_bytes(4, 'little') +
                b'\x00\x00\x00\x00' +
                new_offset.to_bytes(4, 'little') +
                (40).to_bytes(4, 'little') +
                self.width.to_bytes(4, 'little') +
                self.height.to_bytes(4, 'little') +
                b'\x01\x00' +
                (8).to_bytes(2, 'little') +  # 8位
                b'\x00' * 24
        )

        with open(output_path, 'wb') as f:
            f.write(header)
            f.write(palette)
            f.write(new_pixels)


# 使用示例
if __name__ == "__main__":
    conv = BMP24To8Converter("trump.bmp")
    conv.process("trump8.bmp")