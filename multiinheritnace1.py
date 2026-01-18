class Burung:
    def terbang(self):
        print("Burung mengepakkan sayap dan terbang.")
        
class omnivora:
    def makan(self):
        print("Pemakan segalanya.")

class Beo(Burung, omnivora):
    def terbang(self):
        super().terbang()
        super().makan()
        print("Beo juga bisa menirukan suara.")

beo =Beo()
beo.terbang()
beo.makan()        
