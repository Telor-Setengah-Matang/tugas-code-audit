# Program hitung nilai
def h(a, b, c):
    # hitung total
    res = a + b + c
    print("Totalnya adalah:", res)
    
    # cek lulus atau tidak
    if res > 75:
        print("LULUS")
    else:
        print("GAGAL")

# input manual
h(80, 70, 90)
h(50, 50, 50)
