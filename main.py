from os.path import sep

print("Merhaba,","Python","Dünyası")


print("Python","öğrenmek","çok","eğlenceli", sep="-")


adim = input("Adınızı giriniz : ")
print("Adım", end=" ")
print(adim)



print("Python", "Dersleri : ", "\n\t-Konu 1", "\n\t-Konu 2")


isim = "Ahmet"  # string tipinde isim değişkeni tanımladık
yas = 25    # integer tipinde yas değişkeni tanımladık
print(isim)
print(yas)
"""
Tanımladığımız
isim ve yas
değişkenlerini
ayrı ayrı
yazdırdık
"""


ad = "Aylin"
dogum_yili = 1978
boy = 1.59
ogrenci_mi = True
print(f"Benim adım {ad} ve {dogum_yili} yılında doğdum. Boyum {boy} metre ve öğrencilik durumum : {ogrenci_mi}")


favori_meyveler = ["elma", "portakal", "çilek"]
araba_bilgileri = ("BMW", "Z5", 2025)
ogrenci_notlari = {50, 60, 70, 50, 60, 70}
kisi_bilgileri = {"ad" : "Aylin", "soyad" : "Göktuğ", "sehir" : "Ankara"}


str_sayi = "1923"
int_sayi = int(str_sayi)
sonuc = int_sayi + 100
print(sonuc)


str_yas = input("Yaşınızı giriniz : ")
int_yas = int(str_yas)
topla = int_yas + 10
print("10 yıl sonra yaşı : ", topla)


sayi1 = 50
sayi2 = 15
print("Topla : ", sayi1 + sayi2)
print("Çıkar : ", sayi1 - sayi2)
print("Çarp : ", sayi2 * sayi2)
print("Böl : ", sayi1 / sayi2)


sayi = int(input("Bir sayı giriniz : "))
result = None
if sayi > 100:
    result = True
elif sayi < 100:
    result = False
else:
    result = True
print(f"100'den büyük mü : {result}")


kullanici = "admin"
parola = 12345
if(kullanici == "admin" and parola == 12345):
    print("Sisteme logon olabilirsiniz")
else:
    print("Kullanıcı adı veya parola yanlış")


# Yarıçapı 7 olan dairenin alanı ve çevresi :
import math
r = 7
alan = math.pi * math.pow(7,2)
print(f"Dairenin alanı : {alan}")
cevre = 2 * math.pi * r
print(f"Dairenin çevresi : {cevre}")


sayilar = [15, 4, 27, 13, 32, 8]
en_buyuk = max(sayilar)
print(f"En büyük eleman : {en_buyuk}")
en_kucuk = min(sayilar)
print(f"En küçük eleman : {en_kucuk}")
toplam = sum(sayilar)
print(f"Toplam : {toplam}")