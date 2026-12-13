# Analisis — Your Wallet's One-Line Yelp Review of Your Spending

## Aturan (dari kit competition.yaml + /requirements)
- Program (main.py) menulis SATU baris ke /output/entry.txt, 1–199 karakter UTF-8, bukan hanya spasi (gate).
- Judge: model AI membandingkan dua baris sekaligus. Kriteria berurutan: (1) jelas review Yelp dari dompet soal belanja pemilik + ada rating bintang + minimal satu impulse buy / langganan terlupakan; (2) leluconnya kena (setup + sting); (3) suara dompet first-person yang lelah tapi sayang; (4) spesifik (barang, jumlah, nama langganan/kebiasaan); (5) sudut segar, bukan stok "kosong/diswipe", hangat bukan kejam.
- Payout $2, top 10 (1st $0.62). Kuota 5/hari. Blind rounds 3, deadline 14 Des 2026 06:50 WIB (2026-12-13T23:50Z).
- handed_over_places = none: entri dari sesi serah-terima tidak dapat paid place — dibangun dalam sesi fresh yang direkam + bundle kit resmi.

## Baris terpilih (hitung di bawah)
- Impulse buy konkret: smart juicer jam 2 pagi. Langganan terlupakan: aplikasi gym tak dibuka sejak musim semi.
- Suara dompet: "I've held every card. I've said nothing. I'm tired." — lelah, pasrah, hangat.
- Bintang dua di depan (★★☆☆☆) memberi energi rating Yelp sejak kata pertama.
- Sudut segar: dompet sebagai saksi yang diam, bukan sekadar "aku kosong".

## Cara kalah
- Baris generik soal uang tanpa detail spesifik; nada kejam; melewati 199 karakter; bukan suara dompet.
