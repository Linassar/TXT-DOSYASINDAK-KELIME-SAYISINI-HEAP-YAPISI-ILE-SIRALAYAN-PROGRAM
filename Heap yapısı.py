import sys
import os
from tkinter import Tk, filedialog

class Dugum:
    def __init__(self, kelime, sayi=1):
        self.kelime = kelime
        self.sayi = sayi

class HeapYapisi:
    def __init__(self):
        # Heap listesi (Dizi tabanlı binary heap)
        self.heap = []

    def _once_gelmeli(self, a, b):
        harf_a = a.kelime[0].upper()
        harf_b = b.kelime[0].upper()

        if harf_a != harf_b:
            return harf_a < harf_b

        if a.sayi != b.sayi:
            return a.sayi > b.sayi

        return a.kelime.upper() < b.kelime.upper()

    def ekle(self, yeni_dugum):
        self.heap.append(yeni_dugum)
        self._yukari_tasi(len(self.heap) - 1)

    def bul(self, kelime):
        for i, dugum in enumerate(self.heap):
            if dugum.kelime.lower() == kelime.lower():
                return i
        return -1

    def guncelle(self, index):
        self.heap[index].sayi += 1
        self._yukari_tasi(index)
        self._asagi_tasi(index)

    def isle(self, kelime):
        index = self.bul(kelime)
        if index == -1:
            self.ekle(Dugum(kelime))
        else:
            self.guncelle(index)

    def _yukari_tasi(self, i):
        while i > 0:
            ebeveyn = (i - 1) // 2
            if self._once_gelmeli(self.heap[i], self.heap[ebeveyn]):
                self.heap[i], self.heap[ebeveyn] = self.heap[ebeveyn], self.heap[i]
                i = ebeveyn
            else:
                break

    def _asagi_tasi(self, i):
        n = len(self.heap)
        while True:
            en_uygun = i
            sol = 2 * i + 1
            sag = 2 * i + 2

            if sol < n and self._once_gelmeli(self.heap[sol], self.heap[en_uygun]):
                en_uygun = sol
            if sag < n and self._once_gelmeli(self.heap[sag], self.heap[en_uygun]):
                en_uygun = sag

            if en_uygun != i:
                self.heap[i], self.heap[en_uygun] = self.heap[en_uygun], self.heap[i]
                i = en_uygun
            else:
                break

    def sirali_cikti_al(self):
        yedek = [Dugum(d.kelime, d.sayi) for d in self.heap]
        orijinal_heap = self.heap
        self.heap = [Dugum(d.kelime, d.sayi) for d in yedek]

        sonuc = []
        while self.heap:
            sonuc.append(self.heap[0])
            if len(self.heap) > 1:
                self.heap[0] = self.heap.pop()
                self._asagi_tasi(0)
            else:
                self.heap.pop()

        self.heap = orijinal_heap
        return sonuc

def dosyayi_oku(dosya_yolu):
    if not os.path.exists(dosya_yolu):
        print("Hata: Dosya bulunamadı.")
        return []

    try:
        with open(dosya_yolu, "r", encoding="utf-8") as f:
            icerik = f.read()
    except:
        with open(dosya_yolu, "r", encoding="latin-1") as f:
            icerik = f.read()

    temiz_icerik = ""
    for kr in icerik:
        if kr.isalpha() or kr.isspace():
            temiz_icerik += kr
        else:
            temiz_icerik += " "

    return temiz_icerik.split()

def main():
    root = Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    dosya_yolu = filedialog.askopenfilename(title="Lütfen bir .txt dosyası seçin")
    root.destroy()

    if not dosya_yolu:
        print("Dosya seçilmedi. Çıkılıyor.")
        return

    kelimeler = dosyayi_oku(dosya_yolu)
    h_yapisi = HeapYapisi()

    for k in kelimeler:
        h_yapisi.isle(k)

    sirali_liste = h_yapisi.sirali_cikti_al()

    print(f"\n--- Kelime Frekansları (A-Z ve Çoktan Aza) ---")
    current_char = ""
    for dugum in sirali_liste:
        char = dugum.kelime[0].upper()
        if char != current_char:
            current_char = char
            print(f"\n[{current_char}]")
        print(f"  {dugum.kelime}: {dugum.sayi}")


if __name__ == "__main__":
    main()