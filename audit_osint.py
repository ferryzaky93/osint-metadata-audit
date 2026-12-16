import time
import re
from pathlib import Path
from pypdf import PdfReader, PdfWriter
import docx
from PIL import Image

folder = Path("aset_dummy")

# Pola indikator kebocoran internal yang dicari
POLA_BOCOR = re.compile(
    r"(admin_budi|rina_devops|10\.\d+\.\d+\.\d+|C:\\[^\s]+|[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}|-6\.\d+,\s*107\.\d+|/backup_db/)"
)

def ekstrak_teks_aset(target_folder, sertakan_konfig_web=True):
    temuan = {}
    for file in sorted(target_folder.iterdir()):
        isi_meta = ""
        if file.suffix == ".pdf":
            meta = PdfReader(file).metadata or {}
            isi_meta = " ".join(str(v) for v in meta.values())
        elif file.suffix == ".docx":
            cp = docx.Document(file).core_properties
            isi_meta = f"{cp.author} {cp.comments}"
        elif file.suffix == ".jpg":
            exif = Image.open(file).getexif()
            isi_meta = " ".join(str(v) for v in exif.values())
        elif sertakan_konfig_web and file.name in ("robots.txt", ".env.bak", "index.html"):
            isi_meta = file.read_text(errors="ignore")

        cocok = set(POLA_BOCOR.findall(isi_meta))
        if cocok:
            temuan[file.name] = sorted(cocok)
    return temuan

def uji_sanitasi_dokumen():
    folder_bersih = Path("aset_bersih")
    folder_bersih.mkdir(exist_ok=True)

    reader = PdfReader(folder / "laporan_publik.pdf")
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.add_metadata({"/Author": "", "/Creator": "", "/Subject": ""})
    with open(folder_bersih / "laporan_publik.pdf", "wb") as f:
        writer.write(f)

    d = docx.Document(folder / "formulir_mitra.docx")
    d.core_properties.author = ""
    d.core_properties.comments = ""
    d.save(folder_bersih / "formulir_mitra.docx")

    im = Image.open(folder / "foto_kantor.jpg")
    im_clean = Image.new(im.mode, im.size)
    im_clean.putdata(list(im.getdata()))
    im_clean.save(folder_bersih / "foto_kantor.jpg")

    return ekstrak_teks_aset(folder_bersih, sertakan_konfig_web=False)

if __name__ == "__main__":
    mulai = time.perf_counter()

    print("=== 1. MODE STANDAR (Dokumen Saja) ===")
    hasil_dasar = ekstrak_teks_aset(folder, sertakan_konfig_web=False)
    for k, v in hasil_dasar.items():
        print(f"  - {k}: {v}")

    print("\n=== 2. MODE PEMETAAN GABUNGAN (Dokumen + Konfigurasi Web) ===")
    hasil_lengkap = ekstrak_teks_aset(folder, sertakan_konfig_web=True)
    for k, v in hasil_lengkap.items():
        print(f"  - {k}: {v}")

    peta_entitas = {}
    for nama_file, daftar in hasil_lengkap.items():
        for entitas in daftar:
            peta_entitas.setdefault(entitas, []).append(nama_file)

    print("\n=== 3. KORELASI LINTAS-BERKAS (Muncul di >= 2 File) ===")
    for entitas, files in peta_entitas.items():
        if len(files) >= 2:
            print(f"  - '{entitas}' terhubung di: {files}")

    hasil_sanitasi = uji_sanitasi_dokumen()
    durasi_ms = (time.perf_counter() - mulai) * 1000

    unik_dasar = {i for sub in hasil_dasar.values() for i in sub}
    unik_lengkap = {i for sub in hasil_lengkap.values() for i in sub}
    unik_sanitasi = {i for sub in hasil_sanitasi.values() for i in sub}

    print(f"\n[RINGKASAN EVALUASI]")
    print(f"  * Indikator Mode Standar   : {len(unik_dasar)} indikator")
    print(f"  * Indikator Mode Gabungan  : {len(unik_lengkap)} indikator")
    print(f"  * Indikator Pasca-Sanitasi : {len(unik_sanitasi)} indikator")
    print(f"  * Waktu Eksekusi           : {durasi_ms:.2f} ms")
