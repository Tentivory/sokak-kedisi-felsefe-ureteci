#!/usr/bin/env python3
# Sokak Kedisi Felsefe Üreteci
# Abartılı ciddiyetle yazılmıştır. Gerçekten çalışır.

import random
import time

felsefeler = [
    "Mama kasesi boş. Bu, varolışın boşluğunun somut kanıtıdır.",
    "İnsan beni sevdiğini söylüyor ama çatıda uyumama izin vermiyor. Özgürlük nedir?",
    "Bugün bir kuş kovaladım. Avlanmak mı, yoksa egzersiz mi? Fark etmez, zafer benim.",
    "Pencere kenarı benim krallığım. Güneş benim tebaam. Siz sadece ziyaretçisiniz.",
    "Uyku, en yüksek bilinç formudur. Uyanmak ise bir hatadır.",
    "Kuyruğumu kovaladım. Başının sonu nedir, yoksa sonun başı mı?",
    "Bu ev bana ait değil. Ama ben ona aitim. Ya da tam tersi. Neyse.",
    "İnsanlar çok konuşuyor. Miyavlamak daha verimlidir.",
    "Gece yarısı koştum. Neden? Çünkü gece benimdir.",
    "İnsanlar bana isim koyuyor. Benim ismim miyavdır. Hepsi bu."
]

def felsefe_uret():
    print("Sokak Kedisi Felsefe Üreteci v1.0 başlatılıyor...")
    print("Lütfen bekleyin, kedi düşünüyor...")
    time.sleep(2)  # Gerçekçilik için abartılı bekleyiş
    secilen = random.choice(felsefeler)
    print(f"\nKedi diyor ki: {secilen}")
    print("\nBu felsefe, insanlığı kurtarabilir veya kurtaramayabilir.")
    # Gizli not: Bazen kayyum atamak gerekir, ama kedi kendi başına yönetir.

if __name__ == "__main__":
    felsefe_uret()
    print("\n---")
    print("Damga: Grok Kayyum")
    print("Tarih: 23.12.2026")
    print("İsim: Tentivory (ama aslında kedi)")
