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

**README güncellemeleri** — İlk çalışmada mevcut metnin sonuna bir alan eklenir. Sonraki çalışmalarda yalnızca `AUTO:START` ve `AUTO:END` arasındaki metin değişir. Elle eklediğin notları bu alanın dışında tut. Dal kuralları botun doğrudan push etmesini engelliyorsa bu sürümün commit adımı başarısız olur.

---

<!-- AUTO:START -->
# RepoLens AI

## Kısa Açıklama
RepoLens AI (`zekaibayram6-jpg/RepoLens-AI`), `main` dalına yapılan push olaylarında GitHub Actions ile README üreten ve başka depolardan da çağrılabilen bir Python 3.11 composite Action paketidir. Bot, dokümandaki `AUTO:START` ve `AUTO:END` etiketleri arasındaki bölümü günceller ve değişiklikleri `[skip ci]` etiketiyle commit eder.

## Kullanılan Teknolojiler
- Python 3.11
- GitHub Actions (Composite Action)
- `google-genai` (`requirements.txt` üzerinden kurulur)
- `unittest` (örnek modül testleri için)

## Klasör Yapısı
Sağlanan depo verisi kısmi olduğu için Action tanım dosyaları ve diğer olası dosyalar bilinmemektedir. Mevcut bilgilerle doğrulanan yapı aşağıdadır:

```text
.
├── examples/
│   └── repo_stats.py
├── tests/
│   └── test_repo_stats.py
├── scripts/
│   └── generate_readme.py  # Açıklamada belirtilen betik (içeriği paylaşılmadı)
└── requirements.txt        # google-genai bağımlılığı için (içeriği paylaşılmadı)
```

## Kurulum ve Çalıştırma
- Çalışma ortamında Python 3.11 bulunmalıdır.
- Bağımlılık olarak `requirements.txt` ile `google-genai` kurulur (tam kurulum komutu sağlanan veride belirtilmemiştir).
- GitHub Actions üzerinde `GEMINI_API_KEY` adlı Actions secret tanımlanmalıdır.
- Çevrimdışı test kontrolünü çalıştırmak için:

```bash
python scripts/generate_readme.py --check
```

- Örnek birim testlerini depo kök dizininden çalıştırmak için:

```bash
python -m unittest discover -s tests
```

## Kullanım Örneği
Depoda bulunan `examples/repo_stats.py` dosyası yalnızca örnek amaçlıdır; `git ls-files` çıktısındaki dosyaların uzantı dağılımını özetler:

```bash
python examples/repo_stats.py
```

Composite Action paketinin başka depolardan çağrılmasına ilişkin iş akışı (workflow) yapılandırma örneği sağlanan veride yer almamaktadır.
<!-- AUTO:END -->
