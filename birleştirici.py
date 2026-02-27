import os
import zipfile
import shutil
import random
from pathlib import Path
from sklearn.model_selection import train_test_split

# === AYARLAR ===
zip_folder = "C:/Users/tunahan/Desktop/birleştir/dataset"           # Zip dosyalarının bulunduğu klasör
temp_extract = "temp_data"        # Geçici çıkarım klasörü
output_root = "combined_dataset"  # Nihai çıktı klasörü
image_exts = ['.jpg', '.jpeg', '.png']  # Desteklenen görsel uzantıları

# === TEMİZLEME ===
for folder in [temp_extract, output_root]:
    if os.path.exists(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)

# === TÜM ZIP DOSYALARINI AÇ ===
zip_files = [f for f in os.listdir(zip_folder) if f.endswith(".zip")]
print(f"📦 {len(zip_files)} zip dosyası bulundu. Açılıyor...")

for zip_file in zip_files:
    with zipfile.ZipFile(os.path.join(zip_folder, zip_file), 'r') as zip_ref:
        zip_ref.extractall(temp_extract)

# === TÜM GÖRSEL + ETİKET ÇİFTLERİNİ TOPLA ===
all_pairs = []
for root, _, files in os.walk(temp_extract):
    if 'images' in root:
        for file in files:
            if Path(file).suffix.lower() in image_exts:
                img_path = os.path.join(root, file)
                label_path = img_path.replace("images", "labels").rsplit('.', 1)[0] + ".txt"
                if os.path.exists(label_path):
                    all_pairs.append((img_path, label_path))

print(f"✅ Toplam {len(all_pairs)} görsel + etiket çifti bulundu.")

# === KARMA VE AYIR ===
random.shuffle(all_pairs)
train, temp = train_test_split(all_pairs, test_size=0.2, random_state=42)
val, test = train_test_split(temp, test_size=0.5, random_state=42)

splits = {'train': train, 'val': val, 'test': test}

# === YENİ KLASÖRLERİ OLUŞTUR ===
for split in splits:
    os.makedirs(os.path.join(output_root, split, "images"), exist_ok=True)
    os.makedirs(os.path.join(output_root, split, "labels"), exist_ok=True)

# === NUMARA TAKİBİ YAPILAN SAYAÇLAR ===
counters = {'train': 0, 'val': 0, 'test': 0}

# === VERİLERİ KOPYALA ve YENİDEN NUMARALANDIR ===
for split, items in splits.items():
    for (img, lbl) in items:
        idx = counters[split]
        img_ext = Path(img).suffix.lower()

        img_name = f"{split}_{idx:05d}{img_ext}"
        lbl_name = f"{split}_{idx:05d}.txt"

        img_dest = os.path.join(output_root, split, "images", img_name)
        lbl_dest = os.path.join(output_root, split, "labels", lbl_name)

        shutil.copy2(img, img_dest)
        shutil.copy2(lbl, lbl_dest)

        counters[split] += 1

print("🎉 Veriler başarıyla birleştirildi ve sıralı şekilde bölündü.")
