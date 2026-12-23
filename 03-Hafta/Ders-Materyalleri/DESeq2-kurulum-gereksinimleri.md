# DESeq2 atölyesi kurulum gereksinimleri

Bu haftaki `DESeq2-ile-de-analizi.rmd` dosyasını çalıştırmak için güncel bir R
kurulumu, RStudio ve aşağıdaki paketler gereklidir.

## 1. R ve RStudio

R veya RStudio'yu henüz kurmadıysanız, işletim sistemine göre kurulum videolarının bulunduğu [Derse başlamadan önce rehberine](../../01-Hafta/GETTING-STARTED.md) bakın. Kurulumları tamamlayan katılımcılar doğrudan paket kurulumuna geçebilir.

- R 4.3 veya daha yeni bir sürüm: <https://cran.r-project.org/>
- RStudio Desktop: <https://posit.co/download/rstudio-desktop/>

Windows ve macOS için işletim sistemine uygun R yükleyicisini kullanın. WSL gerekmez.

## 2. Paketleri bir kez kurma

RStudio'da **Console** bölümüne aşağıdaki kodu yapıştırıp çalıştırın:

```r
if (!requireNamespace("BiocManager", quietly = TRUE))
    install.packages("BiocManager", repos = "https://cloud.r-project.org")

BiocManager::install(c("DESeq2", "airway", "EnhancedVolcano",
                       "AnnotationDbi", "org.Hs.eg.db", "GEOquery",
                       "clusterProfiler", "enrichplot"),
                     ask = FALSE, update = TRUE)

install.packages(c("tidyverse", "pheatmap", "RColorBrewer"),
                 repos = "https://cloud.r-project.org")

install.packages(c("VennDiagram", "ggvenn", "ggrepel"),
                 repos = "https://cloud.r-project.org")

install.packages(c("rmarkdown", "knitr"),
                 repos = "https://cloud.r-project.org")
```

Bioconductor paketleri `BiocManager` ile kurulmalıdır. Paket kurulumları internet bağlantısı gerektirir ve yalnızca bir kez yapılır. Kurulum sırasında RStudio'nun seçtiği CRAN aynasını kabul edin.

## 3. Kurulumu kontrol etme

```r
packages <- c("airway", "DESeq2", "tidyverse",
              "pheatmap", "EnhancedVolcano", "RColorBrewer",
              "AnnotationDbi", "org.Hs.eg.db", "GEOquery",
              "clusterProfiler", "enrichplot", "rmarkdown", "knitr",
              "VennDiagram", "ggvenn", "ggrepel")

missing <- packages[!vapply(packages, requireNamespace,
                            logical(1), quietly = TRUE)]

if (length(missing) == 0) {
    message("Kurulum tamam: tüm paketler kullanılabilir.")
} else {
    message("Eksik paketler: ", paste(missing, collapse = ", "))
}
```

Kontrol başarılı olduktan sonra `DESeq2-ile-de-analizi.rmd` dosyasını açıp **Knit** düğmesine basın. Rmd dosyasının yanındaki `data` klasöründe `counts-data.csv`, `GSE52778-GEO-full-metadata.csv` ve `airway-sample-metadata.csv` dosyalarının bulunduğundan emin olun. Ders, bu dosyalardan örnek üst verisini R oturumunda hazırlar.

GitHub'da bu klasörün altında görünen [ders sayfasını](README.md)
güncellemek için `Ders-Materyalleri` klasöründe aşağıdaki komutu çalıştırın.

```r
rmarkdown::render("DESeq2-ile-de-analizi.rmd",
                  output_format = "github_document",
                  output_file = "README.md")
```

## Paket listesi

| Paket | Kaynak | Kullanım |
|---|---|---|
| `DESeq2` | Bioconductor | Diferansiyel ekspresyon analizi |
| `airway` | Bioconductor | Örnek airway veri seti |
| `EnhancedVolcano` | Bioconductor | Volcano plot |
| `AnnotationDbi` | Bioconductor | Gene annotation lookup |
| `org.Hs.eg.db` | Bioconductor | Human Ensembl ID to gene-symbol mapping |
| `GEOquery` | Bioconductor | Downloading metadata from GEO |
| `clusterProfiler` | Bioconductor | GSEA and over-representation analysis |
| `enrichplot` | Bioconductor | Enrichment plots such as `dotplot()` |
| `rmarkdown` | CRAN | Rendering the R Markdown document |
| `knitr` | CRAN | Executing R Markdown code chunks |
| `VennDiagram` | CRAN | Venn diagrams |
| `ggvenn` | CRAN | `ggplot2`-uyumlu Venn diyagramları |
| `ggrepel` | CRAN | Non-overlapping plot labels |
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
- `library(clusterProfiler)` çalışırken `aisdk` gibi başka bir paketin eksik olduğu bildirilirse ders dosyasındaki **Paketlerin kurulması** bloğunu yeniden çalıştırın. Bu blok, kurulu görünen paketlerin eksik zorunlu bağımlılıklarını da kurar.
- Paket kurulumunu ve analizi aynı R sürümü ve kütüphane dizinleriyle çalıştırdığınızı kontrol etmek için `R.version.string` ve `.libPaths()` çıktılarına bakın. `R.home()` yalnızca R kurulumunun yerini gösterir.
