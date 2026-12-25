
data = [1, 2, 3, 12, 20, 100, 6, 9, 12, 8, 8, 3]

def print_average(lst):
    avg = sum(lst) / len(lst)
    print(f"1. 平均值: {avg}")

def print_max(lst):
    maximum = max(lst)
    print(f"2. 最大值: {maximum}")

def bubble_sort_output(lst):
    arr = lst.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # 交换元素
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    print(f"3. 冒泡排序结果: {arr}")


def insert_element(lst, index, value):
    arr = lst.copy()
    if index <= len(arr):
        arr.insert(index, value)
        print(f"4. 在索引 {index} 插入 {value} 后: {arr}")
    else:
        print("4. 插入失败：索引超出范围")

def delete_element(lst, index):
    arr = lst.copy()
    if 0 <= index < len(arr):
        removed_value = arr.pop(index)
        print(f"5. 删除索引 {index} (值为 {removed_value}) 后: {arr}")
    else:
        print("5. 删除失败：索引超出范围")


if __name__ == "__main__":
    print(f"原始数据: {data}")
    print("-" * 30)
    print_average(data)
    print_max(data)
    bubble_sort_output(data)
    insert_element(data, 2, 99)
    delete_element(data, 5)