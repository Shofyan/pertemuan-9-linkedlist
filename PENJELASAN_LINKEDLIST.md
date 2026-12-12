# Penjelasan Program Linked List

Dokumen ini menjelaskan sintaks dan alur program pada [`linkedlist.py`](./linkedlist.py). Contohnya memakai **singly linked list** yang menyimpan bilangan bulat (`int`).

## 1. Apa itu linked list?

Linked list adalah kumpulan node yang saling terhubung. Setiap node menyimpan:

1. `value`: data yang disimpan.
2. `next`: referensi ke node berikutnya.

Contoh:

```text
head
  |
  v
[3 | next] -> [4 | next] -> [5 | None]
                                  ^
                                  |
                                 tail
```

`head` menunjuk node pertama, sedangkan `tail` menunjuk node terakhir. `None` menandakan tidak ada node berikutnya.

## 2. Sintaks dasar yang digunakan

| Sintaks | Arti |
| --- | --- |
| `class Nama:` | Membuat cetak biru objek bernama `Nama`. |
| `def nama(self, ...)` | Membuat method. `self` merujuk objek yang sedang menjalankan method. |
| `value: int` | Type hint: nilai ini diharapkan berupa bilangan bulat. Python tidak otomatis menolak tipe lain saat program berjalan. |
| `-> bool` | Type hint bahwa fungsi diharapkan mengembalikan `True` atau `False`. |
| `-> None` | Type hint bahwa method tidak mengembalikan nilai. |
| `Node \| None` | Nilainya bisa berupa objek `Node` atau `None`. |
| `self.nama` | Mengakses atau mengubah atribut milik objek. |
| `=` | Memberi atau mengubah nilai variabel/atribut. |
| `==` | Membandingkan kesamaan nilai. |
| `is` | Memeriksa apakah dua nama menunjuk objek yang sama. |
| `if` / `else` | Memilih blok kode berdasarkan kondisi. |
| `while kondisi:` | Mengulang blok selama kondisi bernilai benar. |
| `return` | Mengakhiri method dan mengirimkan hasilnya kepada pemanggil. |
| `yield` | Menghasilkan satu nilai dari iterator, lalu melanjutkan saat nilai berikutnya diminta. |
| `self._size += 1` | Menambahkan satu ke `_size`; garis bawah di awal nama menandai atribut internal menurut kebiasaan Python. |

Baris `from __future__ import annotations` menunda evaluasi type hint. Ini berguna saat type hint merujuk class yang sedang didefinisikan, seperti `Node | None` di dalam class `Node`.

## 3. Class `Node`

```python
class Node:
    def __init__(self, value: int) -> None:
        self.value: int = value
        self.next: Node | None = None
```

- `class Node:` mendefinisikan satu simpul.
- `__init__` adalah method khusus yang berjalan saat objek dibuat, misalnya `Node(10)`.
- `value: int` menyatakan bahwa data node diharapkan berupa integer.
- `self.value = value` menyimpan data ke dalam node.
- `self.next = None` memulai node tanpa sambungan ke node lain. Saat node disambungkan, `next` akan menunjuk node berikutnya.

## 4. Class `LinkedList`

### Inisialisasi

```python
class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0
```

Saat list dibuat, belum ada node. Karena itu `head` dan `tail` bernilai `None`, dan jumlah node (`_size`) adalah `0`.

### Menambah di awal: `prepend`

```python
def prepend(self, value: int) -> None:
    node = Node(value)
    node.next = self.head
    self.head = node

    if self.tail is None:
        self.tail = node

    self._size += 1
```

1. Buat node baru.
2. Sambungkan node baru ke node yang sebelumnya menjadi `head`.
3. Jadikan node baru sebagai `head`.
4. Jika list tadinya kosong, node baru juga menjadi `tail`.
5. Tambahkan jumlah node.

### Menambah di akhir: `append`

```python
def append(self, value: int) -> None:
    node = Node(value)

    if self.tail is None:
        self.head = node
        self.tail = node
    else:
        self.tail.next = node
        self.tail = node

    self._size += 1
```

Jika list kosong, node baru menjadi `head` sekaligus `tail`. Jika tidak kosong, sambungkan node terakhir ke node baru, lalu perbarui `tail`.

### Mencari nilai: `contains`

```python
def contains(self, value: int) -> bool:
    current = self.head
    while current is not None:
        if current.value == value:
            return True
        current = current.next
    return False
```

`current` berjalan dari `head` menuju node berikutnya. Jika nilai ditemukan, method mengembalikan `True`. Jika mencapai `None`, berarti nilai tidak ditemukan dan hasilnya `False`.

### Menghapus nilai: `remove`

```python
def remove(self, value: int) -> bool:
    previous: Node | None = None
    current = self.head
```

`current` menunjuk node yang sedang diperiksa. `previous` menyimpan node tepat sebelumnya. Keduanya diperlukan agar sambungan bisa diperbaiki saat node dihapus.

Di dalam perulangan, method mencari nilai yang cocok:

- Jika node yang cocok adalah node pertama (`previous is None`), `head` digeser ke node berikutnya.
- Jika bukan node pertama, `previous.next` dilewati ke `current.next`.
- Jika node yang dihapus adalah `tail`, `tail` diperbarui menjadi `previous`.
- `_size` dikurangi dan method mengembalikan `True`.
- Jika tidak cocok, `previous` dan `current` maju satu node.
- Jika seluruh list selesai diperiksa, method mengembalikan `False`.

Jika ada nilai duplikat, hanya **kemunculan pertama** yang dihapus.

## 5. Method khusus Python

### `__iter__`

```python
def __iter__(self):
    current = self.head
    while current is not None:
        yield current.value
        current = current.next
```

Method ini membuat `LinkedList` bisa dibaca satu per satu, misalnya dengan `for` atau `list(daftar)`. `yield` memberikan nilai node saat ini, lalu iterator bergerak ke node berikutnya.

### `__len__`

```python
def __len__(self) -> int:
    return self._size
```

Method ini membuat `len(daftar)` menghasilkan jumlah node. Karena jumlahnya disimpan di `_size`, hasilnya bisa diberikan langsung.

### `__str__`

```python
def __str__(self) -> str:
    return " -> ".join(str(value) for value in self)
```

Method ini menentukan tampilan saat list dicetak dengan `print(daftar)`.

- `for value in self` mengambil nilai melalui `__iter__`.
- `str(value)` mengubah integer menjadi teks.
- `" -> ".join(...)` menggabungkan teks dengan pemisah ` -> `.

## 6. Bagian contoh program

```python
if __name__ == "__main__":
```

`__name__` adalah variabel khusus Python. Kondisi ini benar jika file dijalankan langsung, sehingga contoh di bawahnya tidak berjalan otomatis saat file hanya diimpor dari file lain.

Urutan penambahan pada contoh:

```python
daftar = LinkedList()
daftar.append(10)
daftar.append(20)
daftar.append(30)
daftar.append(40)
daftar.append(50)
daftar.prepend(5)
daftar.prepend(4)
daftar.prepend(3)
```

`append` menambah di belakang, sedangkan `prepend` menambah di depan. Maka urutannya menjadi:

```text
3 -> 4 -> 5 -> 10 -> 20 -> 30 -> 40 -> 50
```

Setelah `daftar.remove(10)`, nilai `10` dihapus:

```text
3 -> 4 -> 5 -> 20 -> 30 -> 40 -> 50
```

## 7. Perkiraan efisiensi

| Operasi | Kompleksitas | Alasan |
| --- | --- | --- |
| `prepend` | O(1) | Hanya memperbarui sambungan di awal. |
| `append` | O(1) | `tail` sudah menunjuk node terakhir. |
| `contains` | O(n) | Dalam kasus terburuk semua node harus diperiksa. |
| `remove` | O(n) | Dalam kasus terburuk nilai berada di node terakhir atau tidak ada. |
| `len` | O(1) | Jumlah node sudah disimpan di `_size`. |
