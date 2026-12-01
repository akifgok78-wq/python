# GÖREV 1 | Kalkış İzni
# Süre: 10 dakika
# Zorluk: Kolay
# Öğrenciden istenen: Kullanıcıdan yakıt miktarını al. Yakıt 10 veya üzerindeyse kalkışa izin ver, değilse yakıtın yetersiz olduğunu belirt.
# ⭐ Bonus – Kritik Yakıt Uyarısı
# Yakıt 5'in altındaysa ayrı bir kritik uyarı göster
f=10
kritik=5
yakit=int(input("Yakitin ne kadar"))

if yakit >= f:
    print("Uçuş Yeterli")
else:
    print("Uçuş Yetersis yakıt doldur")

    if yakit <= kritik:
        print("Yetersis yakıt")
    else:
        print("Yakıtının seviyesi düşük")






