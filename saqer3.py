import numpy as np

# إنشاء مصفوفة ثلاثية الأبعاد
array = np.array([
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[10, 11, 12], [13, 14, 15], [16, 17, 18]],
    [[19, 20, 21], [22, 23, 24], [25, 26, 27]]
])

print("المصفوفة الأصلية:")
print(array)

# 1. إضافة صف
new_row = np.array([[28, 29, 30], [31, 32, 33], [34, 35, 36]])
array = np.append(array, [new_row], axis=0)
print("\nالمصفوفة بعد إضافة صف:")
print(array)

# 2. إضافة عمود
new_col = np.array([[37, 38, 39, 40]])
array = np.append(array, new_col, axis=2)
print("\nالمصفوفة بعد إضافة عمود:")
print(array)

# 3. التعديل على عنصر
array[0, 0, 0] = 100
print("\nالمصفوفة بعد التعديل على عنصر:")
print(array)

# 4. البحث على عنصر
print("\nالبحث على عنصر:")
print(np.where(array == 100))

# 5. حذف عمود
array = np.delete(array, -1, axis=2)
print("\nالمصفوفة بعد حذف عمود:")
print(array)