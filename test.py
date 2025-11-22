# Solution for "Count Even Numbers"
number = 3  # default jumlah angka

def count_even_numbers(numbers):
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count

if __name__ == "__main__":
    first = input("Masukkan jumlah angka (enter untuk default 3): ").strip()

    if first == "":
        n = number              # default: 3
        arr = [1, 2, 3]         # default array
    else:
        n = int(first)
        arr = list(map(int, input("Masukkan angkanya: ").split()))

    print(count_even_numbers(arr))

