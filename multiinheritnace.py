class Burung:
    def terbang(self):
        print("Burung mengepakkan sayap dan terbang.")

class Beo(Burung):
    def terbang(self):
        super().terbang() # Memanggil metode  terbang dari kelas burung
        print("Beo juga bisa menirukan suara.")

beo = Beo()
beo.terbang()
# output
# Burung mengepakkan sayap dan terbang.
# Beo juga bisa menirukan suara.        