# GÖREV 2 | Yakıt Kontrol Fonksiyonu (15 dk)

# İstenen: Yakıt 5 veya üzerindeyse "Uçuşa hazır", değilse "Yetersiz yakıt" sonucunu döndüren fonksiyon yaz.

# 1. ipucu yakit_ekle diye bir fonksiyon oluşturcaksınuz
# 2. ipucu yakit parametresi isteyecek  yani bvbu fonksiyon çağırılrırken yakit bilgisi talep edecek
# 3. ipucu  yakit bilgisini ekledikten sonra return ile çağırıldığı yere döndürücek
# 4. gelen bilgiyi yani çağırdıımız fonksiyonu print içine koyucaz
# 5. önden yakıtımızın kaç olduğuun bir değişkenin içine kayıt edicez.
başlangıçyakıtı=10
def yakit_miktari(yakit):
    if yakıtt >= 10:
        
        return "yakit yeterlidir"
    else:
        return "yakit yetersizddir"

yakıtt=int(input("Yakıtın ne kadar?"))
print(yakit_miktari(yakıtt))
    