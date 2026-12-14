# Eko — Karbon ayak izi hesaplayıcı

Türkçe, mobil uyumlu bir Flask uygulaması. HTML şablonları Jinja ile sunulur; ana sayfa formu aylık enerji, araç ve uçuş tüketiminden yaklaşık karbon ayak izini hesaplar.

## Başlatma

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run --debug
```

Ardından http://127.0.0.1:5000 adresini açın.

## IDE ve GitHub

Projeyi VS Code veya kullandığın başka bir IDE ile açmak için `eko-hesaplayici` klasörünü seç. VS Code kullanıyorsan **File → Open Folder** yolunu izleyebilirsin.

GitHub'da yeni ve boş bir repository oluşturduktan sonra IDE terminalinde proje klasöründe çalıştır:

```bash
git init
git add .
git commit -m "Eko hesaplayıcı ilk sürüm"
git branch -M main
git remote add origin https://github.com/KULLANICI_ADI/REPO_ADI.git
git push -u origin main
```

`KULLANICI_ADI` ve `REPO_ADI` kısımlarını kendi GitHub bilgilerinle değiştir. Git kimliğin yapılandırılmadıysa ilk commit öncesi `git config --global user.name "Adın"` ve `git config --global user.email "GitHub e-posta adresin"` komutlarıyla ayarla.

## Sayfalar ve teknoloji

- `/` — hesaplayıcı ve sonuç dağılımı
- `/rehber` — emisyonları azaltma önerileri
- `/hakkinda` — yöntem ve kapsam
- Flask yönlendirmeleri, Jinja şablon kalıtımı ve değişkenleri
- Duyarlı HTML/CSS; küçük ekranlara ve klavye kullanımına uygun

## Hesaplama varsayımları

Gösterge niteliğindeki yaklaşık katsayılar: elektrik 0,42 kg CO₂e/kWh; doğal gaz 2,0 kg CO₂e/m³; otomobil 0,192 kg CO₂e/km; uçuş 0,255 kg CO₂e/yolcu-km. Gerçek değerler ülke, enerji kaynağı, araç ve uçuş güzergâhına göre değişebilir. Ağaç karşılığı yalnızca kolay anlaşılır bir tahmindir.
