class rana:
    def mawa(self):
        print("venky mawa")
    def bava(self):
        print("raana baava")
class ANR:
    def propertyy(self):
        print("anna purna studios")
    def actor(self):
        print("nen actor avutha")
class Nag(ANR):
    def movies(self):
        print("MAN MADHU du")
    def bigboss(self):
        print("ayana king0 ")
class chay(Nag,rana):
    def songs(self):
        print("vintunnava....?")
    def emc(self):
        print("em maya chesave")
#heirarchial
class akhil(Nag):
    def juva(self):
        print("hello akhil")
akki=akhil()
akki.actor()
akki.propertyy()
akki.bigboss()
akki.movies()
akki.juva()
print("iipuud chay cvi chusdham")
akki1=chay()
akki1.actor()
akki1.propertyy()
akki1.bigboss()
akki1.movies()
akki1.emc()
