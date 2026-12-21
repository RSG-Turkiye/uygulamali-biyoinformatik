# DESeq2 atölyesi kurulum gereksinimleri

Bu haftaki `learning to use DESeq2.rmd` dosyası airway veri seti üzerinde diferansiyel gen ekspresyonu analizi yapar. Katılımcıların bilgisayarlarında güncel bir R kurulumu ve R paketleri olmalıdır. RStudio kullanılması önerilir.

## 1. R ve RStudio

- R 4.3 veya daha yeni bir sürüm: <https://cran.r-project.org/>
- RStudio Desktop: <https://posit.co/download/rstudio-desktop/>

Windows ve macOS için işletim sistemine uygun R yükleyicisini kullanın. WSL gerekmez.

## 2. Paketleri bir kez kurma

RStudio'da **Console** bölümüne aşağıdaki kodu yapıştırıp çalıştırın:

```r
if (!requireNamespace("BiocManager", quietly = TRUE))
    install.packages("BiocManager", repos = "https://cloud.r-project.org")

BiocManager::install(c("DESeq2", "airway", "EnhancedVolcano",
                       "AnnotationDbi", "org.Hs.eg.db", "GEOquery"),
                     ask = FALSE, update = TRUE)

install.packages(c("tidyverse", "pheatmap", "RColorBrewer"),
                 repos = "https://cloud.r-project.org")
```

Bioconductor paketleri `BiocManager` ile kurulmalıdır. Paket kurulumları internet bağlantısı gerektirir ve yalnızca bir kez yapılır. Kurulum sırasında RStudio'nun seçtiği CRAN aynasını kabul edin.

## 3. Kurulumu kontrol etme

```r
packages <- c("airway", "DESeq2", "tidyverse",
              "pheatmap", "EnhancedVolcano", "RColorBrewer",
              "AnnotationDbi", "org.Hs.eg.db", "GEOquery")

missing <- packages[!vapply(packages, requireNamespace,
                            logical(1), quietly = TRUE)]

if (length(missing) == 0) {
    message("Kurulum tamam: tüm paketler kullanılabilir.")
} else {
    message("Eksik paketler: ", paste(missing, collapse = ", "))
}
```

Kontrol başarılı olduktan sonra `learning to use DESeq2.rmd` dosyasını açıp **Knit** düğmesine basın. Rmd dosyasının yanındaki `data` klasöründe `counts_data.csv`, `airway_sample_metadata.csv` ve `sample_info.csv` dosyalarının bulunduğundan emin olun. Rmd dosyasının ilk veri bölümünde tam metadata tablosu okunur ve `sample_info.csv` yeniden üretilir.

## Paket listesi

| Paket | Kaynak | Kullanım |
|---|---|---|
| `DESeq2` | Bioconductor | Diferansiyel ekspresyon analizi |
| `airway` | Bioconductor | Örnek airway veri seti |
| `EnhancedVolcano` | Bioconductor | Volcano plot |
| `AnnotationDbi` | Bioconductor | Gene annotation lookup |
| `org.Hs.eg.db` | Bioconductor | Human Ensembl ID to gene-symbol mapping |
| `GEOquery` | Bioconductor | Downloading metadata from GEO |
| `tidyverse` | CRAN | Veri işleme ve `ggplot2` grafikleri |
| `pheatmap` | CRAN | Isı haritaları |
| `RColorBrewer` | CRAN | Grafik renk paletleri |
| `BiocManager` | CRAN | Bioconductor paketlerini kurmak için |

`DESeq2`, `airway` ve `EnhancedVolcano` birçok bağımlı paketi otomatik olarak kurar. Ayrı ayrı bağımlılık kurmaya gerek yoktur.

## Sorun giderme

- Paket yüklenemiyorsa R sürümünü güncelleyin ve RStudio'yu yeniden başlatın.
- Windows'ta paket kurulumu sırasında kaynak kodu derleme isteyen bir hata görülürse önce R'yi güncelleyin. Gerekirse CRAN'ın önerdiği Rtools sürümünü kurun: <https://cran.r-project.org/bin/windows/Rtools/>
- macOS'ta Apple Silicon (M1/M2/M3/M4) kullananlar Apple Silicon için R yükleyicisini seçmelidir. Intel Mac kullananlar Intel/x86_64 yükleyicisini seçmelidir.
- `there is no package called ...` hatası, ilgili kurulum komutunun tamamlanmadığını gösterir. Kurulum kodunu yeniden çalıştırın.
