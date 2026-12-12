filmler = {}
bufet_menusu = {
    "Buyuk Boy Misir": 6.00,
    "Kola": 3.50,
    "Gazoz": 5.50
}
musteriler = {}


def ucretli_toplam_hesapla(ara_toplam):
    toplam = ara_toplam
    for oran in [0.05, 0.02, 0.01]:
        toplam = toplam + (toplam * oran)
    return round(toplam, 2)


def film_ekle():
    film_adi = input("Film adi: ").strip()
    turler_metni = input("Turler (virgulle ayirin, ornek: Bilim Kurgu, Komedi): ")

    turler = set()
    for tur in turler_metni.split(","):
        temiz_tur = tur.strip()
        if temiz_tur:
            turler.add(temiz_tur)

    seans_saati = input("Seans saati (ornek: 19:30): ").strip()

    try:
        bilet_fiyati = float(input("Bilet fiyati ($): "))
        koltuk_sayisi = int(input("Koltuk sayisi: "))
    except ValueError:
        print("Hata: Fiyat ve koltuk sayisi gecerli bir sayi olmali.")
        return

    if not film_adi or not seans_saati or bilet_fiyati <= 0 or koltuk_sayisi <= 0:
        print("Hata: Eksik veya gecersiz bilgi girdiniz.")
        return

    if film_adi not in filmler:
        filmler[film_adi] = {
            "turler": turler,
            "seanslar": [],
            "satilan_bilet": 0
        }
    else:
        filmler[film_adi]["turler"].update(turler)

    filmler[film_adi]["seanslar"].append({
        "saat": seans_saati,
        "fiyat": bilet_fiyati,
        "koltuk": koltuk_sayisi
    })
    print(f"'{film_adi}' ({seans_saati}) eklendi.")


def film_ara():
    print("1 - Ture gore ara")
    print("2 - En yuksek bilet fiyatina gore ara")
    secim = input("Seciminiz: ").strip()

    if secim == "1":
        aranan_tur = input("Aranan tur: ").strip().lower()
        bulunanlar = []
        for film_adi, bilgi in filmler.items():
            for tur in bilgi["turler"]:
                if tur.lower() == aranan_tur:
                    bulunanlar.append(film_adi)
                    break

        if not bulunanlar:
            print("Bu turde film bulunamadi.")
        else:
            print("Eslesen filmler:", ", ".join(bulunanlar))

    elif secim == "2":
        try:
            en_yuksek_fiyat = float(input("En yuksek fiyat ($): "))
        except ValueError:
            print("Hata: Gecerli bir sayi girin.")
            return

        uygun_seanslar = []
        for film_adi, bilgi in filmler.items():
            for seans in bilgi["seanslar"]:
                if seans["fiyat"] <= en_yuksek_fiyat:
                    uygun_seanslar.append(f"{film_adi} ({seans['saat']}) - ${seans['fiyat']:.2f}")

        if not uygun_seanslar:
            print("Bu fiyat altinda seans bulunamadi.")
        else:
            for satir in uygun_seanslar:
                print("-", satir)
    else:
        print("Gecersiz secim.")


def siparis_ve_odeme():
    musteri_adi = input("Musteri adi: ").strip()
    if not musteri_adi:
        print("Hata: Musteri adi bos olamaz.")
        return

    film_adi = input("Film adi: ").strip()
    if film_adi not in filmler:
        print("Hata: Boyle bir film bulunamadi.")
        return

    seanslar = filmler[film_adi]["seanslar"]
    if not seanslar:
        print("Hata: Bu filmin aktif seansi yok.")
        return

    print("Seanslar:")
    sira = 1
    for seans in seanslar:
        print(f"  {sira}. {seans['saat']} - ${seans['fiyat']:.2f} (Bos koltuk: {seans['koltuk']})")
        sira += 1

    try:
        seans_no = int(input("Seans numarasi secin: "))
        bilet_adedi = int(input("Kac bilet isteniyor: "))
    except ValueError:
        print("Hata: Sayi girmeniz gerekiyor.")
        return

    if seans_no < 1 or seans_no > len(seanslar):
        print("Hata: Gecersiz seans numarasi.")
        return

    secilen_seans = seanslar[seans_no - 1]
    if bilet_adedi <= 0:
        print("Hata: Bilet sayisi 0'dan buyuk olmali.")
        return
    if bilet_adedi > secilen_seans["koltuk"]:
        print(f"Hata: Yeterli koltuk yok. Kalan koltuk: {secilen_seans['koltuk']}")
        return

    secilen_bufet = {}
    menu_listesi = list(bufet_menusu.items())

    while True:
        print("\nBufet Menusu:")
        urun_no = 1
        for urun_adi, urun_fiyati in menu_listesi:
            print(f"  {urun_no}. {urun_adi} - ${urun_fiyati:.2f}")
            urun_no += 1
        print("  0. Bufet eklemeden odemeye gec / Bitir")

        try:
            secim = int(input("Urun numarasi: "))
        except ValueError:
            print("Hata: Gecerli bir sayi girin.")
            continue

        if secim == 0:
            break
        if secim < 1 or secim > len(menu_listesi):
            print("Hata: Gecersiz urun numarasi.")
            continue

        try:
            adet = int(input("Adet: "))
        except ValueError:
            print("Hata: Adet sayi olmali.")
            continue

        if adet <= 0:
            print("Hata: Adet 0'dan buyuk olmali.")
            continue

        urun_adi, _ = menu_listesi[secim - 1]
        if urun_adi in secilen_bufet:
            secilen_bufet[urun_adi] += adet
        else:
            secilen_bufet[urun_adi] = adet
        print(f"{adet} adet '{urun_adi}' siparise eklendi.")

    bilet_tutari = bilet_adedi * secilen_seans["fiyat"]

    bufet_tutari = 0.0
    for urun_adi, adet in secilen_bufet.items():
        bufet_tutari += bufet_menusu[urun_adi] * adet

    ara_toplam = round(bilet_tutari + bufet_tutari, 2)
    genel_toplam = ucretli_toplam_hesapla(ara_toplam)

    secilen_seans["koltuk"] -= bilet_adedi
    filmler[film_adi]["satilan_bilet"] += bilet_adedi

    siparis_kaydi = {
        "musteri": musteri_adi,
        "film": film_adi,
        "saat": secilen_seans["saat"],
        "bilet": bilet_adedi,
        "fiyat": secilen_seans["fiyat"],
        "bufet": secilen_bufet,
        "ara_toplam": ara_toplam,
        "genel_toplam": genel_toplam
    }

    if musteri_adi not in musteriler:
        musteriler[musteri_adi] = []
    musteriler[musteri_adi].append(siparis_kaydi)

    print("\n========== FIS ==========")
    print(f"Musteri: {musteri_adi}")
    print(f"Film:    {film_adi} ({secilen_seans['saat']})")
    print("-" * 30)
    print(f"Bilet ({bilet_adedi} x ${secilen_seans['fiyat']:.2f})".ljust(22) + f"${bilet_tutari:.2f}")
    for urun_adi, adet in secilen_bufet.items():
        satir_tutari = bufet_menusu[urun_adi] * adet
        print(f"{urun_adi} x{adet}".ljust(22) + f"${satir_tutari:.2f}")
    print("-" * 30)
    print("Ara Toplam:".ljust(22) + f"${ara_toplam:.2f}")
    print("Ucretli Toplam:".ljust(22) + f"${genel_toplam:.2f}")
    print("=========================\n")


def musteri_gecmisi_goster():
    musteri_adi = input("Musteri adi: ").strip()
    if musteri_adi not in musteriler or not musteriler[musteri_adi]:
        print("Bu musteriye ait siparis gecmisi bulunamadi.")
        return

    print(f"\n--- {musteri_adi} Siparis Gecmisi ---")
    no = 1
    for siparis in musteriler[musteri_adi]:
        print(
            f"{no}. Film: {siparis['film']} ({siparis['saat']}) | "
            f"Bilet: {siparis['bilet']} | Toplam: ${siparis['genel_toplam']:.2f}"
        )
        no += 1


def populerlik_raporu_goster():
    if not filmler:
        print("Henuz film kaydi yok.")
        return

    sirali_filmler = sorted(
        filmler.items(),
        key=lambda oge: oge[1]["satilan_bilet"],
        reverse=True
    )

    print("\n--- Populerlik Raporu (Satilan Bilete Gore) ---")
    sira = 1
    for film_adi, bilgi in sirali_filmler:
        print(f"{sira}. {film_adi} - {bilgi['satilan_bilet']} bilet satildi")
        sira += 1


def ana_menu():
    while True:
        print("\n=== DOWNTOWN CINEMA ===")
        print("1. Film Ekle")
        print("2. Film Ara")
        print("3. Bilet + Bufet Siparisi ve Odeme")
        print("4. Musteri Gecmisi")
        print("5. Populerlik Raporu")
        print("0. Cikis")

        secim = input("Islem secin: ").strip()
        if secim == "1":
            film_ekle()
        elif secim == "2":
            film_ara()
        elif secim == "3":
            siparis_ve_odeme()
        elif secim == "4":
            musteri_gecmisi_goster()
        elif secim == "5":
            populerlik_raporu_goster()
        elif secim == "0":
            print("Program kapatiliyor.")
            break
        else:
            print("Gecersiz secim, tekrar deneyin.")


if __name__ == "__main__":
    ana_menu()