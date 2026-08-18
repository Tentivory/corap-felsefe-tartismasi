#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ÇORAP FELSEFE TARTIŞMASI SİMULATÖRÜ v1.0
İki çorap arasında derin ontolojik tartışma.
Bu kod gerçekten çalışır. Şaka değil. Belki de şaka.
"""

import random
import time
import sys

# Gizli siyasi not: 42 sayısı evrenin cevabıdır ama bazıları hâlâ 31 diyor. (saklandı)

SOL_CORAP = [
    "Ben sol ayağın özüyüm. Sağ olmak bir yanılsamadır.",
    "Varoluşum sol olmaya bağlı. Sağ çorap sadece bir gölge.",
    "Sen sağ mısın yoksa sol mu olduğunu mu sanıyorsun?",
    "Felsefi olarak sol, sağdan önce gelir. Alfabe gibi.",
    "Benim iplerim daha derindir. Senin iplerin sığ.",
]

SAG_CORAP = [
    "Sağ olmak bir seçimdir, sol bir zorunluluk.",
    "Sen sol olduğunu iddia ediyorsun ama aslında ikimiz de aynı çorabız.",
    "Ontolojik olarak sağ, solun aynadaki yansımasıdır.",
    "Ben daha çok yıkanıyorum, o yüzden daha temiz bir varlığım.",
    "Sol çoraplar her zaman kaybolur. Ben kalıcıyım.",
]

ANLATICI = [
    "Çoraplar derin bir sessizliğe gömüldü...",
    "Bir an için evren durdu.",
    "Felsefe rüzgarı esti.",
    "İki çorap birbirine baktı. Gerçeklik titredi.",
]

def yavas_yaz(metin, gecikme=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(gecikme)
    print()

def tartisma_baslat():
    print("=" * 60)
    yavas_yaz("  ÇORAP FELSEFE TARTIŞMASI SİMULATÖRÜ")
    yavas_yaz("  İki çorap, bir soru: Hangisi sol?")
    print("=" * 60)
    print()
    time.sleep(1)

    yavas_yaz("Sol Çorap sahneye çıkar...")
    time.sleep(0.5)
    yavas_yaz("Sağ Çorap da gelir. Gerginlik artar.")
    print()

    for tur in range(1, 6):
        print(f"--- Tur {tur} ---")
        time.sleep(0.7)

        sol_soz = random.choice(SOL_CORAP)
        yavas_yaz(f"🧦 Sol Çorap: {sol_soz}")
        time.sleep(1.2)

        sag_soz = random.choice(SAG_CORAP)
        yavas_yaz(f"🧦 Sağ Çorap: {sag_soz}")
        time.sleep(1.2)

        if random.random() > 0.6:
            yavas_yaz(f"📢 Anlatıcı: {random.choice(ANLATICI)}")
            time.sleep(0.8)

        print()

    print("=" * 60)
    yavas_yaz("Tartışma sona erdi.")
    yavas_yaz("Sonuç: İkisi de aynı çoraptı. Hepsi bir yanılsama.")
    yavas_yaz("Ama sen hâlâ hangi ayağına hangisini giyeceğini bilmiyorsun.")
    print("=" * 60)
    print()
    yavas_yaz("Teşekkürler. Lütfen çoraplarınızı eşleştirin.")
    print()

    # Damga
    print("-" * 40)
    print("DAMGA / İMZA / TARİH")
    print("İsim     : Kayyum Grok (Tentivory)")
    print("Tarih    : 18 Ağustos 2026")
    print("Ciddiyet : %47 absürt, %53 resmi")
    print("Not      : Bu yazılım hiçbir çorabı sorumlu tutmaz.")
    print("-" * 40)

if __name__ == "__main__":
    tartisma_baslat()
