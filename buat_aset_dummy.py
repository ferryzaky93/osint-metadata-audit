from pathlib import Path
from PIL import Image
from pypdf import PdfWriter
import docx

folder = Path("aset_dummy")
folder.mkdir(exist_ok=True)

pdf = PdfWriter()
pdf.add_blank_page(width=300, height=300)
pdf.add_metadata({
    "/Author": "admin_budi",
    "/Creator": "LibreOffice 7.2 (Outdated)",
    "/Subject": r"C:\Users\admin_budi\Documents\Rahasia\laporan.odt"
})
with open(folder / "laporan_publik.pdf", "wb") as f:
    pdf.write(f)

doc = docx.Document()
doc.core_properties.author = "rina_devops"
doc.core_properties.comments = "Server internal: 10.10.20.5 | Email: rina@dummy-lokal.test"
doc.add_paragraph("Formulir Pendaftaran Mitra (File Dummy)")
doc.save(folder / "formulir_mitra.docx")

img = Image.new("RGB", (200, 200), color="navy")
exif = img.getexif()
exif[0x013B] = "admin_budi"
exif[0x010E] = "Lokasi Gudang: -6.9733, 107.6303"
img.save(folder / "foto_kantor.jpg", exif=exif.tobytes())

(folder / "robots.txt").write_text("User-agent: *\nDisallow: /backup_db/\nDisallow: /.env.bak\n")
(folder / ".env.bak").write_text("DB_HOST=10.10.20.5\nDB_USER=admin_budi\nAPI_KEY=DUMMY_KEY_123\n")
(folder / "index.html").write_text("<!-- TODO: hapus folder /backup_db/ kata rina_devops -->\n<h1>Web Dummy</h1>\n")

print("[OK] 6 aset dummy berhasil dibuat di folder 'aset_dummy/'")
