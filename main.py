import os

TEXT = """Lentera di Dermaga Terakhir

Setiap malam Pak Tua menyalakan lentera di dermaga yang mulai lapuk. Perahunya tak pernah kembali sejak badai lima tahun lalu, tetapi ia tetap menyalakan lampu itu. "Supaya kalau ada yang tersesat, ada yang menunggu," katanya tiap kali ditanya.

Suatu malam seekor burung laut jatuh ke dek, sayapnya basah dan dingin. Pak Tua menyeka sayapnya dengan kain, memberi sepotong ikan kecil, lalu melepasnya ke langit. Burung itu terbang, berputar tiga kali, lalu menghilang di balik kabut.

Esok pagi, di tiang lentera tergantung sepotong kain putih—sama persis dengan kain yang dipakai Pak Tua membalut sayap burung itu. Ia tersenyum, lalu duduk seperti biasa dan menyalakan lenteranya.

Dermaga itu tetap sepi. Tetapi malam-malam berikutnya selalu ada cahaya kecil di langit yang berputar tiga kali sebelum hilang, seolah ada yang menjawab bahwa menunggu tidak pernah sia-sia."""

def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print("wrote entry.txt: " + str(len(TEXT)) + " characters")

if __name__ == "__main__":
    main()
