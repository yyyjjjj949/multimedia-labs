class BMP8To24Converter:
    def __init__(self, input_path):
        with open(input_path, 'rb') as f:
            self.data = f.read()

        # 严格解析头信息
        self.width = int.from_bytes(self.data[18:22], 'little')
        self.height = int.from_bytes(self.data[22:26], 'little')
        self.offset = int.from_bytes(self.data[10:14], 'little')

        # 调色板通常紧跟在 DIB Header (54字节) 后面
        # 长度通常为 (Offset - 54) 字节
        self.palette = self.data[54:self.offset]

    def process(self, output_path):
        # 计算每行字节数（4字节对齐）
        row_size_8 = (8 * self.width + 31) // 32 * 4
        row_size_24 = (24 * self.width + 31) // 32 * 4

        new_pixel_data = bytearray()

        # 逐行处理像素
        for y in range(abs(self.height)):
            row_start = self.offset + y * row_size_8
            new_row = bytearray()

            for x in range(self.width):
                # 1. 获取像素点的索引值值
                pixel_index = self.data[row_start + x]

                # 2. 从调色板寻找 RGB 值 (每个条目4字节: B, G, R, A)
                # 索引必须乘以 4 才能找到对应颜色块
                palette_pos = pixel_index * 4
                if palette_pos + 3 <= len(self.palette):
                    b = self.palette[palette_pos]
                    g = self.palette[palette_pos + 1]
                    r = self.palette[palette_pos + 2]
                else:
                    # 容错处理：如果索引超出调色板范围，设为黑色
                    b = g = r = 0

                new_row += bytes([b, g, r])

            # 3. 24位图的行对齐补零
            while len(new_row) < row_size_24:
                new_row.append(0)
            new_pixel_data += new_row

        # 4. 构建标准的 24 位 BMP 文件头 (14 + 40 = 54 字节)
        new_offset = 54
        new_file_size = new_offset + len(new_pixel_data)

        # 文件头 (File Header)
        file_header = (
                b'BM' +
                new_file_size.to_bytes(4, 'little') +
                b'\x00\x00\x00\x00' +
                new_offset.to_bytes(4, 'little')
        )

        # 信息头 (DIB Header)
        dib_header = (
                (40).to_bytes(4, 'little') +  # Header Size
                self.width.to_bytes(4, 'little') +
                self.height.to_bytes(4, 'little') +
                (1).to_bytes(2, 'little') +  # Planes
                (24).to_bytes(2, 'little') +  # Bit Count (24位)
                (0).to_bytes(4, 'little') +  # Compression (0 = BI_RGB)
                len(new_pixel_data).to_bytes(4, 'little') +  # Image Size
                (2834).to_bytes(4, 'little') +  # X pixels per meter
                (2834).to_bytes(4, 'little') +  # Y pixels per meter
                (0).to_bytes(4, 'little') +  # Colors Used
                (0).to_bytes(4, 'little')  # Important Colors
        )

        with open(output_path, 'wb') as f:
            f.write(file_header)
            f.write(dib_header)
            f.write(new_pixel_data)


if __name__ == "__main__":
    # 请确保 input8.bmp 是实验提供的 8 位素材
    conv = BMP8To24Converter("trump.bmp")
    conv.process("trump24.bmp")