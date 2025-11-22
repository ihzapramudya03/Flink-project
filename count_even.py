# Jumlah angka yang ingin dihitung
n = 5  # <-- kamu bisa ganti di sini

# List angkanya
arr = [1, 2, 3, 4, 5]  # <-- kamu bisa ganti di sini

def count_even_numbers(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count

if __name__ == "__main__":
    print("Jumlah angka:", n)
    print("List angka:", arr)
    print("Jumlah angka genap:", count_even_numbers(arr))
