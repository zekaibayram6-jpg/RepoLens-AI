## Başka bir projeye kurulum

[**repolens.yml dosyasını aç**](examples/repolens.yml) · [Action tanımı](action.yml)

1. Hedef depoda **Settings → Secrets and variables → Actions → New repository secret** yolunu aç. Adı `GEMINI_API_KEY` olan bir secret ekle. Değerini YAML içine yazma. Bu depodaki secret başka depolara otomatik aktarılmaz.
2. Örneği hedef deponun varsayılan dalında **.github/workflows/repolens.yml** olarak kaydet. Kodunu Git ile takip ettiğin bir projede kullan. Python betiğini veya bağımlılık dosyasını kopyalaman gerekmez.
3. **Actions → RepoLens AI** altında çalıştırmayı kontrol et. Elle başlatmak için **Run workflow** düğmesini kullan ve varsayılan dalı seç.

<details>
<summary>Tek dosyalık iş akışını göster</summary>

```yaml
name: RepoLens AI
on:
  push:
    branches: ['**']
  workflow_dispatch:
permissions:
  contents: write
concurrency:
  group: repolens-${{ github.ref }}
  cancel-in-progress: true
jobs:
  readme:
    if: github.ref_name == github.event.repository.default_branch && github.event.deleted != true
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: zekaibayram6-jpg/RepoLens-AI@9a3cbfb6111078c2300151364d0a84c8a8162fe1
        with:
          gemini-api-key: ${{ secrets.GEMINI_API_KEY }}
```

</details>

Action, GitHub üzerinde Ubuntu ortamında çalışır ve kendi Python ortamını kurar. Örnek belirli bir commit'e sabitlenmiştir. Güncellemeler için inceleyip yeni sürümün commit kimliğini kullan. Aynı işi yapan eski bir workflow varsa iki otomasyonu aynı anda çalıştırma.

**Veri ve izinler** — Dosya yolları ve seçilen kaynak kod parçaları Gemini API'ye gönderilir. Filtreler tüm hassas verileri tespit edemez. Yalnızca paylaşma iznin olan projelerde kullan. Kullanım, anahtarın bağlı olduğu Google projesinin kotasına tabidir. İş akışına yalnızca güvendiğin kişilerin yazabildiği bir dalda izin ver.

**README güncellemeleri** — İlk çalışmada mevcut metnin sonuna bir alan eklenir. Sonraki çalışmalarda yalnızca `<!-- AUTO:START -->` ve `<!-- AUTO:END -->` arasındaki metin değişir. Elle eklediğin notları bu alanın dışında tut. Dal kuralları botun doğrudan push etmesini engelliyorsa bu sürümün commit adımı başarısız olur.

---

<!-- AUTO:START -->
# RepoLens AI

## Kısa Açıklama

RepoLens AI (`zekaibayram6-jpg/RepoLens-AI`), GitHub Actions kullanarak `main` dalına yapılan `push` olaylarında otomatik olarak README üreten bir Python 3.11 otomasyonudur. Otomasyon botu, README içerisindeki `AUTO:START` ve `AUTO:END` işaretçileri arasındaki bölümü günceller ve değişiklikleri `[skip ci]` mesajıyla commit eder.

Sağlanan depo verisi kısmi niteliktedir. Mevcut kod örnekleri arasında yalnızca yeni eklenen (`A`) `tests/test_repo_stats.py` test dosyası ve yalnızca örnek amaçlı olan `examples/repo_stats.py` dosyası yer almaktadır; silinen dosya bulunmamaktadır. Otomasyon betiklerinin ve iş akışı dosyalarının tam içeriği sağlanan veride bulunmadığından bu bileşenlerin ayrıntıları bilinmemektedir.

## Kullanılan Teknolojiler

- **Python 3.11**
- **google-genai** (`requirements.txt` üzerinden kurulur; dosyanın tam içeriği sağlanan veride yer almamaktadır)
- **GitHub Actions** (`main` dalına `push` tetikleyicisi ve `GEMINI_API_KEY` secret yapılandırması)
- **Python Standart Kütüphaneleri** (incelenen örnek ve test dosyalarında kullanılanlar): `unittest`, `collections.Counter`, `pathlib.Path`, `subprocess.check_output`
- **Git** (`git ls-files -z` ile izlenen dosyaların listelenmesi ve `[skip ci]` ile commit işlemi)

## Klasör Yapısı

Sağlanan kısmi veride yer alan güncel dosyaların ağaç görünümü aşağıdadır:

```text
RepoLens-AI/
├── examples/
│   └── repo_stats.py        # Depo dosya uzantılarını özetleyen örnek betik
└── tests/
    └── test_repo_stats.py   # repo_stats.py için unittest tabanlı birim testleri
```

Not: Veri kısmi olduğu için `requirements.txt`, `scripts/generate_readme.py` ve GitHub Actions iş akışı yapılandırmaları gibi diğer dosyalar yukarıdaki ağaçta gösterilememiştir ve deponun tam klasör yapısı bilinmemektedir.

## Kurulum ve Çalıştırma

1. Ortamda **Python 3.11** kurulu olduğundan emin olun.
2. `google-genai` bağımlılığını `requirements.txt` üzerinden kurun:

```bash
pip install -r requirements.txt
```

3. GitHub Actions üzerinde otomasyonun çalışabilmesi için depo ayarlarında `GEMINI_API_KEY` adlı bir Actions secret tanımlanmalıdır.
4. Çevrimdışı test doğrulaması için aşağıdaki komutu çalıştırın:

```bash
python scripts/generate_readme.py --check
```

5. Birim testlerini depo kök dizininden çalıştırmak için:

```bash
python -m unittest discover -s tests
```

Not: `scripts/generate_readme.py` dosyasının kaynak kodu ve `--check` dışındaki olası komut satırı parametreleri sağlanan veride bulunmadığından bilinmemektedir.

## Kullanım Örneği

`examples/repo_stats.py` dosyası yalnızca örnek amaçlıdır ve bir Git deposundaki izlenen dosyaların uzantı sayılarını hesaplayıp ekrana yazdırır:

```bash
python examples/repo_stats.py
```

Örnek betik içindeki `summarize` fonksiyonunun Python kodu içerisindeki kullanımı:

```python
from examples.repo_stats import summarize

dosyalar = ["src/main.py", "tests/APP.PY", "docs/page.html", "LICENSE", ""]
ozet = summarize(dosyalar)
print(ozet)
```

Otomatik README üretim sürecinde ise `main` dalına yapılan `push` sonrasında GitHub Actions botu `AUTO:START` ve `AUTO:END` arasındaki alanı günceller ve `[skip ci]` ile commit oluşturur; yerel ortamda çevrimdışı doğrulama için `python scripts/generate_readme.py --check` komutu kullanılır.
<!-- AUTO:END -->
