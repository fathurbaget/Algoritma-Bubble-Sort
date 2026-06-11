"""
SISTEM PEMESANAN BAJU MUSLIM ONLINE
"""

# untuk mengurutkan data berdasarkan kuantitas terbanyak dan tersedikit menggunakan bubble sort
def bubble_sort_qty(data, descending=True):
    d = [x.copy() for x in data]
    n = len(d)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if descending:
                if d[j]["qty"] < d[j+1]["qty"]:
                    d[j], d[j+1] = d[j+1], d[j]
            else:
                if d[j]["qty"] > d[j+1]["qty"]:
                    d[j], d[j+1] = d[j+1], d[j]
    return d

# untuk mengurutkan data berdasarkan harga tertinggi dan terendah menggunakan bubble sort
def bubble_sort_harga(data, descending=True):
    d = [x.copy() for x in data]
    n = len(d)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if descending:
                if d[j]["harga"] < d[j+1]["harga"]:
                    d[j], d[j+1] = d[j+1], d[j]
            else:
                if d[j]["harga"] > d[j+1]["harga"]:
                    d[j], d[j+1] = d[j+1], d[j]
    return d

# untuk mengimpor data dari file txt dan menyimpannya dalam bentuk list
def import_txt(path):
    pesanan = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            cols = [c.strip() for c in line.strip().split(",")]
            if len(cols) < 7:
                continue
            kode, email, nama, invoice, produk, harga, qty = cols[:7]
            pesanan.append({"kode": kode, "email": email, "nama": nama, "invoice": invoice, "produk": produk,
                            "harga": int(harga), "qty": int(qty)})
    return pesanan

def tampilkan(data, judul):
    print(f"\n{judul}")
    print("-" * len(judul))
    for i, p in enumerate(data, 1):
        print(f"{i}. {p['kode']:<5} | {p['email']:<20} | {p['nama']:<22} | {p['invoice']:<25} | {p['produk']:<20} | Harga: Rp{p['harga']:<8} | Qty: {p['qty']}")

pesanan = import_txt("Database Pembelian.txt")
tampilkan(pesanan, "Data pesanan sebelum sorting")
tampilkan(bubble_sort_qty(pesanan, descending=True), "Hasil sorting berdasarkan kuantitas terbanyak")
tampilkan(bubble_sort_qty(pesanan, descending=False), "Hasil sorting berdasarkan kuantitas tersedikit")
tampilkan(bubble_sort_harga(pesanan, descending=True), "Hasil sorting berdasarkan harga tertinggi")
tampilkan(bubble_sort_harga(pesanan, descending=False), "Hasil sorting berdasarkan harga terendah")