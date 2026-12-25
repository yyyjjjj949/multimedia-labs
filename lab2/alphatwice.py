import matplotlib.pyplot as plt
from collections import defaultdict

with open("aliphatwice.txt", "r", encoding="utf-8") as f:
    text = f.read()

letter_count = defaultdict(int)
for char in text:
    if char.isalpha():
        letter_count[char] += 1

print("="*50)
print("📋 所有英文字母统计结果（区分大小写）：")
print("="*50)
for letter in sorted(letter_count.keys()):
    print(f"字母 {letter:<2} 出现次数：{letter_count[letter]:>3} 次")

sorted_letters = sorted(letter_count.items(), key=lambda x: x[1], reverse=True)[:10]
letters = [item[0] for item in sorted_letters]
counts = [item[1] for item in sorted_letters]

print("\n" + "="*50)
print("🏆 出现次数前10的字母排名：")
print("="*50)
for idx, (letter, count) in enumerate(sorted_letters, 1):
    print(f"第{idx:2}名：字母 {letter:<2} → {count} 次")

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.figure(figsize=(10, 6))
plt.bar(letters, counts, color="#87CEEB")
plt.xlabel("英文字母（区分大小写）")
plt.ylabel("出现次数")
plt.title("文本中出现次数最高的10个英文字母")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.savefig("letter_histogram.png", dpi=300, bbox_inches="tight")
plt.close()

print("\n✅ 字母统计完成！直方图已保存为 letter_histogram.png")