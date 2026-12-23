DESeq2 ile Diferansiyel Gen İfadesi Analizi
================
Kurayi Chawatama
2026-12-23

- [Çalışma ortamının hazırlanması](#çalışma-ortamının-hazırlanması)
- [DESeq2 nasıl çalışır?](#deseq2-nasıl-çalışır)
- [Uygulama verisi](#uygulama-verisi)
- [Örnek kalite kontrolü](#örnek-kalite-kontrolü)
- [DESeq2 ile diferansiyel gen ifadesi
  analizi](#deseq2-ile-diferansiyel-gen-ifadesi-analizi)
- [Yolak ve gen kümesi analizi](#yolak-ve-gen-kümesi-analizi)
- [Oturum bilgileri](#oturum-bilgileri)

## Çalışma ortamının hazırlanması

### Paketlerin kurulması

İlk kullanımda eksik paketleri kurmak için aşağıdaki bloğu elle
çalıştırın. Kurulum internet bağlantısı gerektirir. **Knit** sırasında
bu blok atlanır. R ve RStudio kurulumu için [kurulum
rehberine](DESeq2-kurulum-gereksinimleri.md) bakın.

``` r
cran_packages <- c("BiocManager", "knitr", "rmarkdown", "tidyverse",
                   "pheatmap", "ggrepel", "ggvenn")
bioc_packages <- c("DESeq2", "EnhancedVolcano", "AnnotationDbi", "org.Hs.eg.db",
                   "clusterProfiler", "enrichplot", "GEOquery")

missing_cran <- setdiff(cran_packages, rownames(installed.packages()))
if (length(missing_cran) > 0L) {
  install.packages(missing_cran, repos = "https://cloud.r-project.org")
}

# Kurulu görünen paketlerin eksik zorunlu bağımlılıklarını da denetleyin.
package_db <- installed.packages()
required_packages <- c(cran_packages, bioc_packages)
dependencies <- tools::package_dependencies(
  required_packages, db = package_db,
  which = c("Depends", "Imports", "LinkingTo"), recursive = TRUE
)
missing_packages <- setdiff(c(required_packages, unlist(dependencies)),
                            rownames(package_db))
if (length(missing_packages) > 0L) {
  BiocManager::install(missing_packages, ask = FALSE, update = FALSE)
}
```

### R oturumunun hazırlanması

Analizi blok blok çalıştırıyorsanız isteğe bağlı temizleme bloğunu
oturumun başında elle çalıştırabilirsiniz. Bu blok R çalışma alanındaki
görünür ve gizli nesneleri siler. **Knit** sırasında bu blok atlanır.

``` r
rm(list = ls(all.names = TRUE))
invisible(gc())
```

``` r
# Sayıları yazdırırken bilimsel gösterimden kaçının.
options(scipen = 999, stringsAsFactors = FALSE, dplyr.summarise.inform = FALSE)

# Rastgelelik içeren adımları tekrarlanabilir kılın.
set.seed(123)
```

### Paketlerin yüklenmesi

Paketleri kurduktan sonra her yeni R oturumunda aşağıdaki bloğu
çalıştırın.

``` r
library(DESeq2)
library(tidyverse)
```

    ## Warning in system("timedatectl", intern = TRUE): running command 'timedatectl'
    ## had status 1

``` r
library(pheatmap)
library(EnhancedVolcano)
library(AnnotationDbi)
library(org.Hs.eg.db)
library(clusterProfiler)
library(enrichplot)
library(ggvenn)
```

Ders dosyaları, R Markdown dosyasının yanındaki `data` ve `assets`
klasörlerinden okunur. Kod bloklarını elle çalıştırırken çalışma dizini
bu R Markdown dosyasının bulunduğu klasör olmalıdır.

## DESeq2 nasıl çalışır?

`DESeqDataSetFromMatrix()`, `DESeqDataSet` nesnesini (`dds`) üç girdiden
oluşturur.

1.  **`countData`** — Ham okuma sayımlarının matrisi.
2.  **`colData`** — Her örnek için deney koşullarını içeren veri
    çerçevesi.
3.  **`design`** — Sayımların `colData` içindeki değişkenlerle
    ilişkisini belirten model formülü.

`DESeq()` şu adımları uygular.

1.  Etkin kütüphane büyüklüklerindeki farkları hesaba katmak için
    oranların medyanı yöntemiyle **her örnek için bir büyüklük faktörü**
    tahmin eder.
2.  Her gen için bir yayılım parametresi (`dispersion`) tahmin eder.
    Ortalama ile yayılım arasındaki eğilimi kullanarak bu tahminleri
    kararlı hâle getirir.
3.  Model formülünü ve büyüklük faktörlerini kullanarak ham sayımlara
    negatif binom genelleştirilmiş doğrusal modeli uydurur ve log₂ kat
    değişimlerini tahmin eder.
4.  Varsayılan olarak Wald testi uygular. `results()`, p değerlerini ve
    Benjamini–Hochberg yöntemiyle düzeltilmiş p değerlerini verir.

### Bulk RNA-seq verisinde sıfır sayımlar

Sıfır sayım, ilgili örnekte o gene hiçbir okuma atanmamış olması
demektir. Gen ifade edilmiyor olabilir veya ifade düzeyi, o dizileme
derinliğinde saptanamayacak kadar düşük olabilir. Filtrelenmemiş
`airway` sayım matrisinde gen–örnek değerlerinin %61,1’i sıfırdır.
30.208 genin sayımı sekiz örneğin tamamında sıfırdır.

`SRR1039508` örneğinin histogramı, filtreleme öncesindeki ham okuma
sayımlarını genler arasında gösterir. `log2(sayım + 1)` dönüşümü uzun
sağ kuyruğu sıkıştırır ve sıfır sayımları sıfırda tutar. Kırmızı sütunda
yalnızca sıfır sayımlar yer alır.

``` r
counts_data <- as.matrix(read.csv("data/counts-data.csv", row.names = 1,
                                 check.names = FALSE))
sample_id <- "SRR1039508"
sample_counts <- counts_data[, sample_id]
log_counts <- log2(sample_counts + 1)
bin_width <- 0.25
histogram_breaks <- seq(-bin_width / 2,
                        max(log_counts) + bin_width,
                        by = bin_width)

hist(log_counts, breaks = histogram_breaks,
     col = c("#B2182B", rep("#2166AC", length(histogram_breaks) - 2)),
     border = "white", xlab = "log2(ham okuma sayımı + 1)", ylab = "Gen sayısı",
     main = paste(sample_id, "örneğinde ham sayımlar"))
```

<img src="assets/github/tek-ornek-sayim-histogrami-1.png" alt="" width="90%" style="display: block; margin: auto;" />

Bu örnekte 39.044 genin sayımı sıfırdır (%61,3). Aşağıdaki şekil, sıfır
sayımların sekiz örneğe nasıl dağıldığını gösterir.

<div class="figure" style="text-align: center">

<img src="assets/bulk-rnaseq-zero-counts.png" alt="airway veri setinde kaç örnekte sıfır sayım görüldüğüne göre genlerin dağılımı." width="90%" />
<p class="caption">

airway veri setinde kaç örnekte sıfır sayım görüldüğüne göre genlerin
dağılımı.
</p>

</div>

**Sıfır şişkinliği** (*zero inflation*), belirli bir sayım modelinin
öngördüğünden daha fazla sıfır gözlenmesidir. Her iki grafik de farklı
ifade düzeylerine sahip genleri bir arada gösterir. Bu nedenle yüksek
sıfır oranı tek başına sıfır şişkinliğini belirlemeye yetmez. Negatif
binom modelinde beklenen sayım düşük olduğunda sıfır gözleme olasılığı
yüksek olabilir. DESeq2, bulk RNA-seq sayımları için bu modeli kullanır.
[Gözlem ağırlıkları ve sıfır
şişkinliği](https://pmc.ncbi.nlm.nih.gov/articles/PMC6251479/)

### Negatif binom modeli neden kullanılır?

Okuma sayımları negatif olmayan tam sayılardır. Poisson modelinde
varyans ortalamaya eşittir. Deney tasarımı ve dizileme derinliği hesaba
katıldığında bile bir genin sayımları biyolojik tekrarlar arasında
Poisson modelinin öngördüğünden daha fazla değişkenlik gösterebilir.
Negatif binom modeli bu **aşırı yayılımı** (*overdispersion*)
modelleyebilir. Beklenen sayımı `μ` ve yayılım parametresi `α` olan bir
genin varyansı `μ + αμ²` olur. DESeq2, her genin yayılımını tahmin
ederken diğer genlerden de bilgi kullanır. [DESeq2 yöntem
makalesi](https://pmc.ncbi.nlm.nih.gov/articles/PMC4302049/)

<div class="figure" style="text-align: center">

<img src="assets/negative-binomial-count-model.png" alt="Ortalaması dört olan Poisson ve negatif binom dağılımları. Negatif binom dağılımında sıfır ve yüksek sayımların olasılığı daha fazladır." width="90%" />
<p class="caption">

Ortalaması dört olan Poisson ve negatif binom dağılımları. Negatif binom
dağılımında sıfır ve yüksek sayımların olasılığı daha fazladır.
</p>

</div>

### Geometrik ortalamayla normalizasyon

DESeq2’nin varsayılan **oranların medyanı** yöntemi, örnekler arasında
bir referans oluşturur.

1.  Her gen için tüm örneklerdeki ham sayımların geometrik ortalamasını
    hesaplayın.
2.  Her örnekte bir genin ham sayımını o genin referansına bölün.
    Geometrik ortalaması sıfır olan genleri oran hesabına katmayın.
3.  Her örnek için oranların medyanını alın. Bu değer örneğin büyüklük
    faktörüdür (*size factor*). Normalize sayımı elde etmek için ham
    sayımı bu faktöre bölün.

<div class="figure" style="text-align: center">

<img src="assets/deseq2-median-of-ratios.png" alt="Dört gen ve iki örnekle normalizasyon hesabı. Oranların medyanı A için 0,5 ve B için 2 verir. Referansı sıfır olan gen büyüklük faktörü hesabına katılmaz." width="90%" />
<p class="caption">

Dört gen ve iki örnekle normalizasyon hesabı. Oranların medyanı A için
0,5 ve B için 2 verir. Referansı sıfır olan gen büyüklük faktörü
hesabına katılmaz.
</p>

</div>

Geometrik ortalama her gen için ortak bir referans sağlar. Medyan,
genler arasındaki tipik ölçek farkını tahmin eder. Yöntem, ifade
değişimleri genlerin bir bölümüyle sınırlı olduğunda veya artışlar ve
azalışlar dengeli olduğunda iyi çalışır. Örnekte, normalizasyon 1. ve 2.
genlerdeki ortak kütüphane ölçeği farkını giderir. 3. gendeki dört
katlık fark korunur. 4. gen yalnızca büyüklük faktörü tahminine katılmaz
ve sıfır sayımı bölme işleminden sonra da sıfır kalır. DESeq2 modeli ham
sayımlara uydurur ve büyüklük faktörlerini beklenen sayımların hesabına
katar. [DESeq2 normalizasyon
belgeleri](https://www.bioconductor.org/packages/devel/bioc/manuals/DESeq2/man/DESeq2.pdf)

## Uygulama verisi

Uygulama, Himes ve arkadaşlarının hava yolu düz kası hücrelerinde
glukokortikoide yanıt veren CRISPLD2 genini incelediği RNA-seq
çalışmasına dayanır. Çalışmanın verileri GEO’da GSE52778 erişim
numarasıyla yayımlanmıştır. [Çalışma
makalesi](https://doi.org/10.1371/journal.pone.0099625),
[GSE52778](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52778)

Aşağıdaki isteğe bağlı kod, örnek üst verisinin tamamını GEO’dan
indirmeyi gösterir. İndirilen üst veri ayrı bir CSV dosyasına yazılır.
Belge oluşturulurken bu kod bloğu çalıştırılmaz. Uygulama, depodaki
dosyalarla internet bağlantısı olmadan yürütülebilir.

``` r
geo <- GEOquery::getGEO("GSE52778", GSEMatrix = TRUE)[[1]]
geo_metadata <- Biobase::pData(geo)
write.csv(geo_metadata, "data/GSE52778-GEO-metadata-download.csv", row.names = FALSE)
```

Sayım matrisi ve örnek üst verileri `data` klasöründe bulunur. Üst veri
tablosunun tamamını saklayıp DESeq2 için gereken sütunlarla daha küçük
bir tablo oluşturacağız. Bu dosyalar sayesinde ders sırasında `airway`
paketini yüklemeden aynı analizi çalıştırabiliriz.

### Verinin kaynağı ve ön işleme

Örnek üst verisinin kaynağı GEO’nun GSE52778 serisidir. Gen düzeyindeki
tam sayı sayımları Bioconductor’ın `airway` veri setinden gelir. Bu
sayımlar, dizileme okumaları işlenerek elde edilmiştir. Derste *ham
sayım* ifadesi, DESeq2 normalizasyonu öncesindeki bu sayımları belirtir.
GEO’nun ek dosya olarak sunduğu FPKM matrisi normalize edilmiş değerler
içerir. Sayım matrisini SRA okumalarından elde etmek için okumaları
indirmek, kalite kontrolü yapmak, hizalama veya miktar tahmini yapmak ve
gen düzeyinde sayım elde etmek gerekir. Bu ön işleme adımlarını sonraki
derste ele alacağız.

``` r
# airway veri setindeki örneklere ait üst verinin tamamını okuyun.
airway_metadata <- read.csv("data/GSE52778-GEO-full-metadata.csv",
                            check.names = FALSE)

# GEO'nun sütun adlarını ders boyunca kullanılan kısa adlarla eşleştirin.
if (all(c("treatment:ch1", "cell line:ch1") %in% names(airway_metadata))) {
  airway_metadata$treatment <- airway_metadata[["treatment:ch1"]]
  airway_metadata$cellLine <- airway_metadata[["cell line:ch1"]]
}
stopifnot(all(c("geo_accession", "treatment", "cellLine") %in% names(airway_metadata)))

# GEO örneklerini, sayım matrisinin sütunlarındaki SRA çalıştırma kimlikleriyle eşleştirin.
geo_to_run <- read.csv("data/airway-sample-metadata.csv",
                       row.names = 1, check.names = FALSE)
airway_metadata$run <- geo_to_run$Run[match(airway_metadata$geo_accession,
                                            geo_to_run$SampleName)]

# GEO'da dört tedavi grubu vardır. Sayım matrisi, deksametazon ve kontrol
# gruplarındaki sekiz örneği içerir. Albuterol içeren grupları dışarıda bırakın.
airway_metadata <- airway_metadata[airway_metadata$treatment %in%
                                   c("Untreated", "Dexamethasone"), ]

# Karşılaştırma için gereken sütunları saklayın.
sample_info <- airway_metadata[, c("run", "cellLine", "treatment")]
rownames(sample_info) <- sample_info$run
sample_info$run <- NULL

# Analizde kullanılacak grup etiketlerini ve sütun adını tanımlayın.
sample_info$treatment <- sub("Dexamethasone", "treated", sample_info$treatment)
sample_info$treatment <- sub("Untreated", "untreated", sample_info$treatment)
names(sample_info)[names(sample_info) == "treatment"] <- "dexamethasone"

sample_info
```

    ##            cellLine dexamethasone
    ## SRR1039508   N61311     untreated
    ## SRR1039509   N61311       treated
    ## SRR1039512  N052611     untreated
    ## SRR1039513  N052611       treated
    ## SRR1039516  N080611     untreated
    ## SRR1039517  N080611       treated
    ## SRR1039520  N061011     untreated
    ## SRR1039521  N061011       treated

## Örnek kalite kontrolü

Sekiz örneğin tamamını PCA ve örnekler arası korelasyonla inceleyin.
Sayım verisini, grup bilgisine dayanmadan varyans dengeleyici dönüşümle
(VST) hazırlayın. Bu dönüşüm kalite kontrolü içindir. Diferansiyel ifade
modeli ham tam sayı sayımlarını kullanır.

``` r
stopifnot(setequal(colnames(counts_data), rownames(sample_info)),
          !anyNA(counts_data))
sample_info <- sample_info[colnames(counts_data), , drop = FALSE]
sample_info$cellLine <- factor(sample_info$cellLine)
sample_info$dexamethasone <- factor(sample_info$dexamethasone,
                                    levels = c("untreated", "treated"))

dds_qc <- DESeqDataSetFromMatrix(countData = counts_data,
                                colData = sample_info, design = ~ 1)
dds_qc <- dds_qc[rowSums(counts(dds_qc)) >= 10, ]
vst_qc <- vst(dds_qc, blind = TRUE)

group_labels <- c(untreated = "Kontrol", treated = "Deksametazon")
group_colors <- c(Kontrol = "#30343B", Deksametazon = "#A36B00")
cell_line_colors <- c(N052611 = "#9884BA", N061011 = "#75A88C",
                      N080611 = "#C88799", N61311 = "#8999AC")
sample_annotation <- data.frame(
  "Grup" = unname(group_labels[as.character(sample_info$dexamethasone)]),
  "Hücre hattı" = sample_info$cellLine,
  row.names = rownames(sample_info), check.names = FALSE
)
annotation_colors <- list(Grup = group_colors, "Hücre hattı" = cell_line_colors)
heatmap_palette <- colorRampPalette(c("#2166AC", "#F7F7F7", "#B2182B"))(101)
```

### Temel bileşen analizi (PCA)

Her nokta bir örneği gösterir. Renkler tedavi grubunu, şekiller hücre
hattını belirtir. PC1 ve PC2, en değişken 500 gen üzerinden örnekler
arasındaki değişkenliği özetler.

``` r
pca_data <- plotPCA(vst_qc, intgroup = c("dexamethasone", "cellLine"),
                    returnData = TRUE)
```

    ## using ntop=500 top features by variance

``` r
variance_pct <- round(100 * attr(pca_data, "percentVar"))

ggplot(pca_data, aes(PC1, PC2, colour = dexamethasone)) +
  geom_point(aes(shape = cellLine), size = 3) +
  ggrepel::geom_text_repel(aes(label = name), seed = 123, show.legend = FALSE) +
  scale_colour_manual(values = setNames(group_colors, names(group_labels)),
                      labels = group_labels) +
  labs(title = "Sekiz örneğin temel bileşen analizi",
       x = paste0("PC1 (%", variance_pct[1], " varyans)"),
       y = paste0("PC2 (%", variance_pct[2], " varyans)"),
       colour = "Grup", shape = "Hücre hattı") +
  theme_minimal()
```

![](assets/github/temel-bilesen-analizi-1.png)<!-- -->

### Örnekler arası korelasyon

Pearson korelasyonunu VST değerlerinden hesaplayın. Mavi, grafikteki
daha düşük korelasyonları, kırmızı ise daha yüksek korelasyonları
gösterir. Renk ölçeğinin alt sınırı, gözlenen en düşük korelasyonu
kapsayacak biçimde belirlenir. Kümeleme için `1 − korelasyon`
kullanılır.

``` r
sample_cor <- cor(assay(vst_qc), method = "pearson")
cor_tree <- hclust(as.dist(1 - sample_cor), method = "complete")
cor_min <- min(0.99, floor(100 * min(sample_cor)) / 100)
cor_breaks <- seq(cor_min, 1, length.out = length(heatmap_palette) + 1L)
# Kümeleme sonrası koyu hücrelerde açık renk yazı kullanın.
ordered_cor <- sample_cor[cor_tree$order, cor_tree$order]
number_colors <- ifelse(abs(ordered_cor - mean(c(cor_min, 1))) >
                          (1 - cor_min) / 3, "white", "black")

pheatmap(sample_cor,
         cluster_rows = cor_tree,
         cluster_cols = cor_tree,
         annotation_col = sample_annotation,
         annotation_colors = annotation_colors,
         color = heatmap_palette,
         breaks = cor_breaks,
         display_numbers = TRUE, number_format = "%.3f",
         number_color = as.vector(number_colors), angle_col = "45",
         main = "Örnekler arası Pearson korelasyonu")
```

![](assets/github/ornek-korelasyonu-1.png)<!-- -->

### Analize alınacak örnekler

N080611 hücre hattının kontrol ve tedavi örnekleri, PCA’da PC2 boyunca
aynı yönde ayrılıyor. Atölye uygulamasında bu iki örneği birlikte
dışarıda bırakıyoruz. Her iki koşul için de eşleşmiş üç hücre hattı
kalıyor. PCA’daki ayrışma tek başına teknik bir sorun olduğunu
göstermez. Gerçek bir analizde örnek çıkarma kararını deney kayıtları ve
kalite ölçümleriyle değerlendirin.

``` r
exclude_samples <- c("SRR1039516", "SRR1039517")
stopifnot(all(exclude_samples %in% colnames(counts_data)))
analysis_samples <- setdiff(colnames(counts_data), exclude_samples)
analysis_metadata <- droplevels(sample_info[analysis_samples, , drop = FALSE])
table(analysis_metadata$cellLine, analysis_metadata$dexamethasone)
```

    ##          
    ##           untreated treated
    ##   N052611         1       1
    ##   N061011         1       1
    ##   N61311          1       1

## DESeq2 ile diferansiyel gen ifadesi analizi

Kalan örneklerin ham sayımlarından yeni bir `DESeqDataSet` oluşturun.
Aynı hücre hattı hem kontrol hem de deksametazon örneği sağladığı için
modelde hücre hattını hesaba katın. DESeq2, büyüklük faktörlerini ve
yayılımı bu alt küme üzerinde yeniden tahmin eder.

``` r
dds <- DESeqDataSetFromMatrix(
  countData = counts_data[, analysis_samples, drop = FALSE],
  colData = analysis_metadata,
  design = ~ cellLine + dexamethasone
)
dds <- dds[rowSums(counts(dds)) >= 10, ]
dds <- DESeq(dds)
```

    ## estimating size factors

    ## estimating dispersions

    ## gene-wise dispersion estimates

    ## mean-dispersion relationship

    ## final dispersion estimates

    ## fitting model and testing

``` r
res <- results(dds, contrast = c("dexamethasone", "treated", "untreated"),
               alpha = 0.05)
summary(res)
```

    ## 
    ## out of 21028 with nonzero total read count
    ## adjusted p-value < 0.05
    ## LFC > 0 (up)       : 1794, 8.5%
    ## LFC < 0 (down)     : 1375, 6.5%
    ## outliers [1]       : 0, 0%
    ## low counts [2]     : 5300, 25%
    ## (mean count < 10)
    ## [1] see 'cooksCutoff' argument of ?results
    ## [2] see 'independentFiltering' argument of ?results

### DE sonuç tablosunu okuma

Her gen için **p değeri**, gözlenen farkın gerçekte hiç fark yokken
(*sıfır hipotezi*) ortaya çıkma olasılığına dair kanıttır. Binlerce gen
aynı anda sınandığı için yalnızca ham p değerlerine bakmak çok sayıda
yanlış pozitif üretebilir. **`padj`**, çoklu test (multiple-testing, MT)
düzeltmesi uygulanmış p değeridir ve bu derste Benjamini–Hochberg (BH)
yöntemiyle beklenen yanlış keşif oranını (FDR) kontrol eder.

İki yaygın MT yaklaşımı şunlardır: **Bonferroni**, aile-wise hata
oranını kontrol eder ve daha katıdır; **BH**, FDR’yi kontrol eder ve
genom çapındaki keşif analizlerinde genellikle daha fazla güce sahiptir.
DESeq2’nin `results()` çıktısındaki `padj` BH düzeltmesidir. Bu iki
yöntemin hata oranı, güç ve yorumlanabilirlik bakımından
karşılaştırmasını ev ödevi için arka plan okuması olarak inceleyin.

``` r
de_table <- as.data.frame(res) |>
  tibble::rownames_to_column("Ensembl") |>
  dplyr::select(Ensembl, baseMean, log2FoldChange, lfcSE, stat, pvalue, padj)

knitr::kable(head(de_table, 10), digits = 4,
             caption = "DESeq2 sonuçlarının ilk 10 satırı")
```

| Ensembl         |  baseMean | log2FoldChange |  lfcSE |    stat | pvalue |   padj |
|:----------------|----------:|---------------:|-------:|--------:|-------:|-------:|
| ENSG00000000003 |  607.8634 |        -0.3856 | 0.1342 | -2.8726 | 0.0041 | 0.0233 |
| ENSG00000000419 |  475.4813 |         0.2105 | 0.1457 |  1.4443 | 0.1487 | 0.3710 |
| ENSG00000000457 |  223.3300 |        -0.0135 | 0.1863 | -0.0724 | 0.9423 | 0.9817 |
| ENSG00000000460 |   54.1417 |         0.0822 | 0.3568 |  0.2303 | 0.8178 | 0.9278 |
| ENSG00000000971 | 5064.8002 |         0.4131 | 0.1037 |  3.9841 | 0.0001 | 0.0007 |
| ENSG00000001036 | 1232.8335 |        -0.2436 | 0.1140 | -2.1362 | 0.0327 | 0.1264 |
| ENSG00000001084 |  564.5504 |         0.0899 | 0.1648 |  0.5456 | 0.5854 | 0.8086 |
| ENSG00000001167 |  304.1745 |        -0.5311 | 0.1657 | -3.2054 | 0.0013 | 0.0092 |
| ENSG00000001460 |  170.8218 |        -0.0105 | 0.2146 | -0.0487 | 0.9611 | 0.9870 |
| ENSG00000001461 | 2801.3112 |         0.0254 | 0.1086 |  0.2343 | 0.8148 | 0.9269 |

DESeq2 sonuçlarının ilk 10 satırı

`baseMean` normalize edilmiş ortalama sayımı, `log2FoldChange` iki koşul
arasındaki log₂ kat değişimini, `lfcSE` bunun standart hatasını ve
`stat` Wald istatistiğini gösterir. `pvalue` ham, `padj` ise BH ile
düzeltilmiş değerdir.

### Ham ve normalize sayımların karşılaştırılması

İki panelde aynı genler, örnek sırası, dönüşüm ve y ekseni kullanılır.
`log2(sayım + 1)` dönüşümü sıfır sayımları grafikte tutar. Her örneği
iki panelde karşılaştırarak büyüklük faktörünün etkisini görebilirsiniz.

``` r
normalized_counts <- counts(dds, normalized = TRUE)
raw_log <- log2(counts(dds) + 1)
normalized_log <- log2(normalized_counts + 1)
count_limits <- range(raw_log, normalized_log)

previous_par <- par(mfrow = c(1, 2), mar = c(7, 4, 3, 1))
boxplot(raw_log, main = "Ham sayımlar", ylim = count_limits,
        ylab = "log2(sayım + 1)", las = 2, cex.axis = 0.8, col = "#9cdcfe")
boxplot(normalized_log, main = "Normalize sayımlar", ylim = count_limits,
        ylab = "log2(sayım + 1)", las = 2, cex.axis = 0.8, col = "#4ec9b0")
```

![](assets/github/ham-ve-normalize-sayimlar-1.png)<!-- -->

``` r
par(previous_par)
```

### MA ve yayılım grafikleri

Bu iki tanı grafiğini DESeq2 modelini uydurduktan sonra inceleyin. MA
grafiği, tahmin edilen ifade değişimlerini özetler ve sistematik
kaymaları fark etmeye yardımcı olur. Yayılım grafiği, modelin genler
arasındaki ortalama–yayılım ilişkisini ne kadar iyi yakaladığını
gösterir.

#### MA grafiği

Her nokta bir gendir. Yatay eksende örnekler arasındaki ortalama
normalize sayım, dikey eksende deksametazonun kontrole göre log₂ kat
değişimi vardır. Mavi noktalar, düzeltilmiş p değeri 0,05’in altında
olan genleri gösterir. [DESeq2 kılavuzu · MA
grafiği](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#ma-plot)

``` r
plotMA(res, main = "MA grafiği (FDR eşiği %5)",
       xlab = "Ortalama normalize sayım", ylab = "log2 kat değişimi")
```

![](assets/github/ma-grafigi-1.png)<!-- -->

**Nasıl okunur?** İfadesi değişmeyen genlerin kat değişimleri sıfır
çevresinde dağılır. Düşük sayımlarda daha geniş saçılım görülebilir.
Genlerin büyük bölümü geniş bir sayım aralığında aynı yöne kayıyorsa
veya nokta bulutunun merkezi sayım düzeyiyle birlikte değişiyorsa
normalizasyonu, karşılaştırma yönünü ve deney tasarımını gözden geçirin.
Geniş bir biyolojik yanıt da asimetri yaratabilir. Grafiği deney
bilgileriyle birlikte değerlendirin. [DESeq2 kılavuzu · Normalizasyon
için kontrol
genleri](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#control-features-for-estimating-size-factors)

<div class="figure" style="text-align: center">

<img src="assets/ma-grafigi-tani-ornekleri.png" alt="Benzetilmiş MA grafikleri. Solda nokta bulutu sıfır çevresinde, sağda ise ortalama sayımla birlikte sistematik olarak kayıyor. Renkli çizgi, benzetimde nokta bulutunun merkezini gösteriyor." width="90%" />
<p class="caption">

Benzetilmiş MA grafikleri. Solda nokta bulutu sıfır çevresinde, sağda
ise ortalama sayımla birlikte sistematik olarak kayıyor. Renkli çizgi,
benzetimde nokta bulutunun merkezini gösteriyor.
</p>

</div>

#### Yayılım grafiği

Her genin ortalama normalize sayımı ile negatif binom modelindeki
yayılım tahmini logaritmik eksenlerde gösterilir. Siyah noktalar genlere
ayrı ayrı uydurulan yayılım tahminleridir. Kırmızı eğri, genler
genelindeki ortalama–yayılım eğilimidir. Mavi noktalar testte kullanılan
son tahminleri gösterir. [DESeq2 kılavuzu · Yayılım grafiği ve eğri
seçenekleri](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#dispersion-plot-and-fitting-alternatives)

``` r
dispersion_colors <- c("black", "red", "dodgerblue")
plotDispEsts(dds, main = "Yayılım grafiği", legend = FALSE,
             genecol = dispersion_colors[1], fitcol = dispersion_colors[2],
             finalcol = dispersion_colors[3],
             xlab = "Ortalama normalize sayım", ylab = "Yayılım")
legend("bottomright", c("Gen bazında tahmin", "Uydurulan eğri", "Son tahmin"),
       pch = 16, col = dispersion_colors, bg = "white")
```

![](assets/github/yayilim-grafigi-1.png)<!-- -->

**Nasıl okunur?** Kırmızı eğrinin, gen bazındaki tahminlerin genel
eğilimini izlemesini bekleriz. Son tahminler çoğunlukla eğriye yaklaşır.
DESeq2, aykırı olarak işaretlediği bazı tahminleri eğriye doğru çekmez.
Geniş bir sayım aralığında siyah noktalar kırmızı eğrinin sistematik
olarak üstünde veya altında kalıyorsa eğri uyumunu ve model mesajlarını
inceleyin. Uygun eğrinin biçimi veriye göre değişebilir. [DESeq2
kılavuzu · Yerel ve ortalama yayılım
eğrileri](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#local-or-mean-dispersion-fit)

<div class="figure" style="text-align: center">

<img src="assets/yayilim-grafigi-tani-ornekleri.png" alt="Benzetilmiş yayılım grafikleri. Solda kırmızı eğri gen bazındaki tahminlerin genel eğilimini izliyor. Sağda orta sayım aralığında nokta bulutunun altında kalıyor." width="90%" />
<p class="caption">

Benzetilmiş yayılım grafikleri. Solda kırmızı eğri gen bazındaki
tahminlerin genel eğilimini izliyor. Sağda orta sayım aralığında nokta
bulutunun altında kalıyor.
</p>

</div>

### Volkan grafiği

Grafikte düzeltilmiş p değeri 0,05’in altında ve mutlak log₂ kat
değişimi 0,5’in üzerinde olan genleri işaretleyin. Bu iki eşiği geçen
genlerden en küçük düzeltilmiş p değerine sahip 15 tanesini etiketleyin.

``` r
volcano <- as.data.frame(res)
volcano <- volcano[is.finite(volcano$log2FoldChange) & is.finite(volcano$padj), ]
p_cutoff <- 0.05
fc_cutoff <- 0.5
significant <- which(volcano$padj < p_cutoff &
                       abs(volcano$log2FoldChange) > fc_cutoff)
label_rows <- head(significant[order(volcano$padj[significant])], 15)

plot_volcano <- function(labels, subtitle) {
  EnhancedVolcano(
    volcano, lab = labels, selectLab = labels[label_rows],
    x = "log2FoldChange", y = "padj",
    xlab = "log2 kat değişimi", ylab = expression(-log[10] * "(düzeltilmiş p değeri)"),
    pCutoff = p_cutoff, FCcutoff = fc_cutoff,
    drawConnectors = TRUE, labSize = 3.5,
    legendLabels = c("Eşik altı", "Kat değişimi", "Düzeltilmiş p değeri", "Her iki eşik"),
    title = "Deksametazon ve kontrol grupları",
    subtitle = subtitle, caption = paste(nrow(volcano), "gen")
  )
}

plot_volcano(rownames(volcano), "Ensembl kimlikleri")
```

    ## Warning: Using `size` aesthetic for lines was deprecated in ggplot2 3.4.0.
    ## ℹ Please use `linewidth` instead.
    ## ℹ The deprecated feature was likely used in the EnhancedVolcano package.
    ##   Please report the issue to the authors.
    ## This warning is displayed once per session.
    ## Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
    ## generated.

    ## Warning: The `size` argument of `element_line()` is deprecated as of ggplot2 3.4.0.
    ## ℹ Please use the `linewidth` argument instead.
    ## ℹ The deprecated feature was likely used in the EnhancedVolcano package.
    ##   Please report the issue to the authors.
    ## This warning is displayed once per session.
    ## Call `lifecycle::last_lifecycle_warnings()` to see where this warning was
    ## generated.

![](assets/github/volkan-ensembl-1.png)<!-- -->

İlk grafikteki uzun Ensembl kimliklerini okumak ve birbirinden ayırt
etmek zor. `AnnotationDbi` paketinin `mapIds()` işleviyle bu kimlikleri
insan gen anotasyonu veritabanı `org.Hs.eg.db` üzerinden gen
sembollerine eşleyin. Bir sembol bulunamazsa etikette Ensembl kimliğini
kullanın. İkinci grafikte aynı genler, noktalar ve eşikler kullanılır.
Gen sembolleri, sonraki ısı haritasının satır etiketlerinde de
kullanılır.

``` r
gene_symbols <- AnnotationDbi::mapIds(
  org.Hs.eg.db, keys = rownames(volcano), keytype = "ENSEMBL",
  column = "SYMBOL", multiVals = "first"
)
```

    ## 'select()' returned 1:many mapping between keys and columns

``` r
gene_labels <- unname(gene_symbols[rownames(volcano)])
missing_labels <- is.na(gene_labels) | gene_labels == ""
gene_labels[missing_labels] <- rownames(volcano)[missing_labels]
names(gene_labels) <- rownames(volcano)
gene_labels[] <- make.unique(gene_labels)

plot_volcano(gene_labels, "Gen sembolleri")
```

![](assets/github/volkan-gen-sembolleri-1.png)<!-- -->

### Anlamlı genlerin yönlerine göre Venn diyagramı

Gen sembollerine çevrilmiş volkan grafiğinden sonra, anlamlı genleri
yönlerine göre iki kümeye ayırabiliriz. Up regüle ve down regüle
kümelerin çakışması, aynı genin iki zıt yönde sınıflandırılıp
sınıflandırılmadığını gösterir. Bu veri setinde çakışmanın sıfır olması
beklenir; Venn diyagramı burada gen listesinin büyüklüğünü ve yönlere
göre dağılımını hızlıca özetler. Renkler ders boyunca kullanılan mavi
(aşağı) ve kırmızı (yukarı) paletten seçilmiştir.

``` r
up_genes <- rownames(volcano)[volcano$padj < p_cutoff &
                                volcano$log2FoldChange > fc_cutoff]
down_genes <- rownames(volcano)[volcano$padj < p_cutoff &
                                  volcano$log2FoldChange < -fc_cutoff]

venn_sets <- list(
  `Up regüle` = unname(gene_labels[up_genes]),
  `Down regüle` = unname(gene_labels[down_genes])
)

ggvenn(
  venn_sets,
  fill_color = c("#B2182B", "#2166AC"),
  stroke_color = c("#B2182B", "#2166AC"),
  stroke_size = 1,
  set_name_size = 4.5,
  text_size = 5,
  show_percentage = FALSE
) +
  labs(title = "Anlamlı gen kümelerinin yönlere göre dağılımı") +
  theme(plot.title = element_text(hjust = 0.5, face = "bold"))
```

<div class="figure" style="text-align: center">

<img src="assets/github/anlamli-gen-venn-1.png" alt="Deksametazon ve kontrol karşılaştırmasında anlamlı up regüle ve down regüle gen kümeleri." width="95%" />
<p class="caption">

Deksametazon ve kontrol karşılaştırmasında anlamlı up regüle ve down
regüle gen kümeleri.
</p>

</div>

### Düzeltilmiş p değerine göre ilk 20 genin ısı haritası

Düzeltilmiş p değeri en küçük 20 geni gösterin. Önce normalize sayımlara
`log2(sayım + 1)` dönüşümü uygulayın, sonra her genden kendi
ortalamasını çıkarın. Mavi, genin ortalamasının altında kalan ifade
düzeylerini, kırmızı ise üstünde kalan düzeyleri gösterir.

``` r
top_genes <- head(rownames(volcano)[order(volcano$padj)], 20)
expression_matrix <- log2(normalized_counts[top_genes, , drop = FALSE] + 1)
expression_diff <- sweep(expression_matrix, 1, rowMeans(expression_matrix), "-")
rownames(expression_diff) <- gene_labels[top_genes]
color_limit <- max(abs(expression_diff), .Machine$double.eps)
analysis_annotation_colors <- annotation_colors
analysis_annotation_colors[["Hücre hattı"]] <- cell_line_colors[levels(analysis_metadata$cellLine)]

pheatmap(expression_diff,
         annotation_col = sample_annotation[colnames(expression_diff), , drop = FALSE],
         annotation_colors = analysis_annotation_colors,
         color = heatmap_palette,
         breaks = seq(-color_limit, color_limit, length.out = length(heatmap_palette) + 1L),
         fontsize_row = 8, angle_col = "45",
         main = "İlk 20 genin ifadesi\nGen ortalamasından fark (log2 ölçeği)")
```

![](assets/github/gen-ifadesi-isi-haritasi-1.png)<!-- -->

## Yolak ve gen kümesi analizi

Gen Ontolojisi analizlerinde Ensembl kimliklerini Entrez kimliklerine
eşleyin. Aşırı temsil analizi (ORA), eşikleri geçen genleri kullanır.
Gen kümesi zenginleşme analizi (GSEA), geçerli kimliği ve Wald
istatistiği olan tüm genleri sıralar.

### Aşırı temsil analizi (ORA)

``` r
entrez_ids <- AnnotationDbi::mapIds(
  org.Hs.eg.db, keys = rownames(res), keytype = "ENSEMBL",
  column = "ENTREZID", multiVals = "first"
)
```

    ## 'select()' returned 1:many mapping between keys and columns

``` r
tested <- !is.na(res$padj) & !is.na(entrez_ids)
selected <- tested & res$padj < 0.05 & abs(res$log2FoldChange) > 1

ora_go <- enrichGO(gene = unique(unname(entrez_ids[selected])),
                   universe = unique(unname(entrez_ids[tested])),
                   OrgDb = org.Hs.eg.db, keyType = "ENTREZID", ont = "BP",
                   pvalueCutoff = 0.05, qvalueCutoff = 0.05, readable = TRUE)

if (nrow(as.data.frame(ora_go)) > 0L) {
  dotplot(ora_go, showCategory = 15) +
    labs(title = "Anlamlı ifade değişimi gösteren genlerle ORA",
         x = "Gen oranı", size = "Gen sayısı", colour = "Düzeltilmiş p değeri")
} else {
  message("ORA eşiklerini geçen Gen Ontolojisi terimi bulunamadı.")
}
```

    ## Ignoring unknown labels:
    ## • colour : "Düzeltilmiş p değeri"

![](assets/github/ora-1.png)<!-- -->

### GSEA’da birikimli zenginleşme skoru

Her gen kümesi için sıfırdan başlayın ve işaretli Wald istatistiği en
yüksek genden en düşük olana doğru ilerleyin. Gen **kümedeyse** (*hit*)
skor, genin mutlak Wald istatistiğinin kümedeki genlerin mutlak Wald
istatistikleri toplamına oranı kadar artar. Gen **küme dışındaysa**
(*miss*) skor, `1 / küme dışındaki gen sayısı` kadar azalır. Artışların
toplamı +1, azalışların toplamı −1 olduğu için listenin sonunda skor
yeniden sıfır olur.

<div class="figure" style="text-align: center">

<img src="assets/gsea-running-enrichment-score.png" alt="On örnek gen için ağırlıklı GSEA skoru. Sıfırdan en büyük sapma üçüncü sırada görülür ve ES +0,78 olur." width="90%" />
<p class="caption">

On örnek gen için ağırlıklı GSEA skoru. Sıfırdan en büyük sapma üçüncü
sırada görülür ve ES +0,78 olur.
</p>

</div>

**Zenginleşme skoru (ES)**, birikimli skorun sıfırdan en uzak değeridir
ve işareti korunur. Pozitif bir ES, kümedeki genlerin listenin başında,
yani deksametazon verilen grup yönünde yoğunlaştığını gösterir. Negatif
bir ES, kümedeki genlerin listenin sonunda, yani kontrol grubu yönünde
yoğunlaştığını gösterir. [GSEA algoritmasının özgün
makalesi](https://software.broadinstitute.org/gsea/doc/subramanian_tamayo_gsea_pnas.pdf)

``` r
gsea_ranked <- setNames(res$stat, unname(entrez_ids))
gsea_ranked <- gsea_ranked[!is.na(names(gsea_ranked)) & is.finite(gsea_ranked)]
# Bir Entrez kimliği birden çok kez eşleşirse en büyük mutlak Wald değerini tutun.
gsea_ranked <- gsea_ranked[order(abs(gsea_ranked), decreasing = TRUE)]
gsea_ranked <- sort(gsea_ranked[!duplicated(names(gsea_ranked))], decreasing = TRUE)

gsea_go <- gseGO(geneList = gsea_ranked, OrgDb = org.Hs.eg.db,
                 keyType = "ENTREZID", ont = "BP", minGSSize = 10,
                 maxGSSize = 500, pvalueCutoff = 0.05, verbose = FALSE)
```

    ## Warning in prepare_gsea_inputs(geneList, scoreType, exponent): There are ties
    ## in the preranked stats (0.18% of the list). The order of those tied genes will
    ## be arbitrary, which may produce unexpected results.

    ## Warning in gsea(geneList = geneList, gene_sets = geneSets, weight = weight, :
    ## There were 2 pathways for which P-values were not calculated properly due to
    ## unbalanced gene-level statistic values. For such pathways pvalue, NES and
    ## log2err are set to NA. You can try to increase nPermSimple.

    ## Warning in calculate_qvalue(gsea_res$pvalue): Invalid p-values detected (NA,
    ## non-finite, <0, or >1). qvalue will be computed on valid p-values only.

    ## Warning in enrichit::gsea_gson(geneList = geneList, exponent = exponent, : NA
    ## values detected in gene set IDs. Replacing with string 'NA'.

    ## Warning in enrichit::gsea_gson(geneList = geneList, exponent = exponent, :
    ## Duplicate gene set IDs detected: NA... (Total 1). Unique suffixes added.

``` r
gsea_results <- as.data.frame(gsea_go)
plottable <- is.finite(gsea_results$enrichmentScore) & is.finite(gsea_results$p.adjust)
gsea_terms <- head(gsea_results[plottable, ], 15)
if (nrow(gsea_terms) == 0L) {
  message("GSEA eşiğini geçen Gen Ontolojisi terimi bulunamadı.")
}
```

### GSEA sonuç tablosunu okuma

GSEA tablosunda `Description` gen kümesinin adını, `setSize` kümedeki
gen sayısını ve `enrichmentScore` (ES) sıralanmış listenin en büyük
kümülatif sapmasını gösterir. `NES`, gen kümesi büyüklüğünü hesaba katan
normalize ES; `pvalue` ham zenginleşme p değeri; `p.adjust` ise BH ile
düzeltilmiş p değeridir. `qvalue` FDR’nin alternatif bir özetidir.
`leading_edge`, ES’ye en çok katkı veren genlerin konum ve kimlik
özetini taşır. Aşağıdaki tablo, grafiklerde gösterilen ilk terimlerin
ham alanlarını görmeyi sağlar. Bu alanların permütasyon, FDR ve gen
kümesi büyüklüğüyle ilişkisini ev ödevi arka plan okumasında inceleyin.

``` r
gsea_table <- gsea_results |>
  dplyr::select(dplyr::any_of(c(
    "ID", "Description", "setSize", "enrichmentScore", "NES",
    "pvalue", "p.adjust", "qvalue", "leading_edge"
  )))

knitr::kable(head(gsea_table, 10), digits = 4,
             caption = "GSEA sonuçlarının ilk 10 satırı")
```

|  | ID | Description | setSize | enrichmentScore | NES | pvalue | p.adjust | qvalue | leading_edge |
|:---|:---|:---|---:|---:|---:|---:|---:|---:|:---|
| <GO:0003283> | <GO:0003283> | atrial septum development | 11 | -0.8879 | -2.1238 | 0.0000 | 0.0078 | 0.0034 | tags=36%, list=2%, signal=36% |
| <GO:0006418> | <GO:0006418> | tRNA aminoacylation for protein translation | 44 | -0.6451 | -2.1210 | 0.0000 | 0.0078 | 0.0034 | tags=25%, list=8%, signal=23% |
| <GO:0003230> | <GO:0003230> | cardiac atrium development | 19 | -0.7979 | -2.1203 | 0.0000 | 0.0078 | 0.0034 | tags=32%, list=3%, signal=31% |
| <GO:0046324> | <GO:0046324> | regulation of D-glucose import across plasma membrane | 37 | 0.7228 | 2.0381 | 0.0000 | 0.0094 | 0.0041 | tags=57%, list=14%, signal=49% |
| <GO:0003228> | <GO:0003228> | atrial cardiac muscle tissue development | 12 | -0.8399 | -2.0260 | 0.0001 | 0.0210 | 0.0092 | tags=58%, list=8%, signal=54% |
| <GO:0043038> | <GO:0043038> | amino acid activation | 47 | -0.6180 | -2.0229 | 0.0001 | 0.0133 | 0.0058 | tags=23%, list=8%, signal=22% |
| <GO:0043039> | <GO:0043039> | tRNA aminoacylation | 47 | -0.6180 | -2.0229 | 0.0001 | 0.0133 | 0.0058 | tags=23%, list=8%, signal=22% |
| <GO:0098704> | <GO:0098704> | carbohydrate import across plasma membrane | 51 | 0.6743 | 2.0192 | 0.0000 | 0.0078 | 0.0034 | tags=47%, list=14%, signal=40% |
| <GO:0098708> | <GO:0098708> | D-glucose import across plasma membrane | 51 | 0.6743 | 2.0192 | 0.0000 | 0.0078 | 0.0034 | tags=47%, list=14%, signal=40% |
| <GO:0140271> | <GO:0140271> | hexose import across plasma membrane | 51 | 0.6743 | 2.0192 | 0.0000 | 0.0078 | 0.0034 | tags=47%, list=14%, signal=40% |

GSEA sonuçlarının ilk 10 satırı

#### Wald istatistiklerinin yoğunluk grafiği

Önce sırt grafiğine (*ridge plot*) bakın. Her eğri, bir gen kümesinin
zenginleşmesine en çok katkı yapan genlerin (*leading edge*) Wald
istatistiklerinin dağılımını gösterir. [enrichplot ridgeplot
belgeleri](https://bioc.r-universe.dev/enrichplot/doc/manual.html#ridgeplot)

``` r
if (nrow(gsea_terms) > 0L) {
  enrichplot::ridgeplot(gsea_go, showCategory = gsea_terms$ID,
                        core_enrichment = TRUE, fill = "p.adjust") +
    labs(title = "GSEA: Zenginleşmeye katkı yapan genler",
         x = "İşaretli Wald istatistiği", y = NULL) +
    guides(fill = guide_colourbar(title = "Düzeltilmiş p değeri"))
}
```

    ## Picking joint bandwidth of 1.55

![](assets/github/gsea-yogunluk-grafigi-1.png)<!-- -->

#### Zenginleşme skoru ve düzeltilmiş p değeri

Eğriler örtüştüğünde terimleri karşılaştırmak zorlaşır. Nokta grafiği
aynı terimleri iki ölçüyle özetler. Her noktanın yatay konumu işaretli
zenginleşme skorunu (ES), rengi ise Benjamini–Hochberg yöntemiyle
düzeltilmiş p değerini gösterir.

``` r
if (nrow(gsea_terms) > 0L) {
  term_labels <- setNames(stringr::str_wrap(gsea_terms$Description, width = 34),
                          gsea_terms$ID)

  ggplot(gsea_terms, aes(x = enrichmentScore, y = reorder(ID, enrichmentScore))) +
    geom_vline(xintercept = 0, linetype = "dashed", colour = "grey55") +
    geom_point(aes(colour = p.adjust), size = 3) +
    scale_x_continuous(limits = function(limits) range(limits, 0)) +
    scale_y_discrete(labels = term_labels) +
    scale_colour_gradient(low = "#B2182B", high = "#2166AC",
                          labels = scales::label_scientific()) +
    labs(title = "Sıralanmış DESeq2 genleriyle GSEA",
         x = "Zenginleşme skoru (ES)", y = NULL, colour = "Düzeltilmiş p değeri") +
    theme_bw()
}
```

![](assets/github/gsea-nokta-grafigi-1.png)<!-- -->

## Oturum bilgileri

Analizin sonunda `sessionInfo()` çıktısını rapora ekleyin. Bu çıktı,
analizin yürütüldüğü R sürümünü, işletim sistemini ve yüklenen
paketlerin sürümlerini kaydeder. Analizi tekrarlarken veya farklı
sonuçların nedenini araştırırken iki oturumun çalışma ortamını
karşılaştırabilirsiniz.

``` r
sessionInfo()
```

    ## R version 4.6.1 (2026-06-24)
    ## Platform: x86_64-pc-linux-gnu
    ## Running under: Ubuntu 26.04.1 LTS
    ## 
    ## Matrix products: default
    ## BLAS:   /usr/lib/x86_64-linux-gnu/blas/libblas.so.3.12.1 
    ## LAPACK: /usr/lib/x86_64-linux-gnu/lapack/liblapack.so.3.12.1;  LAPACK version 3.12.0
    ## 
    ## locale:
    ##  [1] LC_CTYPE=C.UTF-8       LC_NUMERIC=C           LC_TIME=C.UTF-8       
    ##  [4] LC_COLLATE=C.UTF-8     LC_MONETARY=C.UTF-8    LC_MESSAGES=C.UTF-8   
    ##  [7] LC_PAPER=C.UTF-8       LC_NAME=C              LC_ADDRESS=C          
    ## [10] LC_TELEPHONE=C         LC_MEASUREMENT=C.UTF-8 LC_IDENTIFICATION=C   
    ## 
    ## time zone: Europe/Istanbul
    ## tzcode source: system (glibc)
    ## 
    ## attached base packages:
    ## [1] stats4    stats     graphics  grDevices utils     datasets  methods  
    ## [8] base     
    ## 
    ## other attached packages:
    ##  [1] ggvenn_0.1.19               enrichplot_1.32.0          
    ##  [3] clusterProfiler_4.20.0      org.Hs.eg.db_3.23.1        
    ##  [5] AnnotationDbi_1.74.0        EnhancedVolcano_1.30.0     
    ##  [7] ggrepel_0.9.8               pheatmap_1.0.13            
    ##  [9] lubridate_1.9.5             forcats_1.0.1              
    ## [11] stringr_1.6.0               dplyr_1.2.1                
    ## [13] purrr_1.2.2                 readr_2.2.0                
    ## [15] tidyr_1.3.2                 tibble_3.3.1               
    ## [17] ggplot2_4.0.3               tidyverse_2.0.0            
    ## [19] DESeq2_1.52.0               SummarizedExperiment_1.42.0
    ## [21] Biobase_2.72.0              MatrixGenerics_1.24.0      
    ## [23] matrixStats_1.5.0           GenomicRanges_1.64.0       
    ## [25] Seqinfo_1.2.0               IRanges_2.46.0             
    ## [27] S4Vectors_0.50.1            BiocGenerics_0.58.1        
    ## [29] generics_0.1.4             
    ## 
    ## loaded via a namespace (and not attached):
    ##   [1] RColorBrewer_1.1-3      jsonlite_2.0.0          tidydr_0.0.6           
    ##   [4] magrittr_2.0.5          ggtangle_0.1.2          farver_2.1.2           
    ##   [7] rmarkdown_2.31          fs_2.1.0                vctrs_0.7.3            
    ##  [10] memoise_2.0.1           ggtree_4.2.0            htmltools_0.5.9        
    ##  [13] S4Arrays_1.12.0         SparseArray_1.12.2      gridGraphics_0.5-1     
    ##  [16] htmlwidgets_1.6.4       plyr_1.8.9              httr2_1.3.0            
    ##  [19] cachem_1.1.0            igraph_2.3.3            lifecycle_1.0.5        
    ##  [22] pkgconfig_2.0.3         gson_0.2.0              Matrix_1.7-5           
    ##  [25] R6_2.6.1                fastmap_1.2.0           digest_0.6.39          
    ##  [28] aplot_0.3.1             ggnewscale_0.5.2        patchwork_1.3.2        
    ##  [31] aisdk_1.4.12            ps_1.9.3                RSQLite_3.53.3         
    ##  [34] labeling_0.4.3          timechange_0.4.0        httr_1.4.8             
    ##  [37] polyclip_1.10-7         abind_1.4-8             compiler_4.6.1         
    ##  [40] bit64_4.8.2             fontquiver_0.2.1        withr_3.0.3            
    ##  [43] S7_0.2.2                BiocParallel_1.46.0     DBI_1.3.0              
    ##  [46] ggforce_0.5.0           MASS_7.3-66             rappdirs_0.3.4         
    ##  [49] DelayedArray_0.38.2     tools_4.6.1             otel_0.2.0             
    ##  [52] ape_5.8-1               scatterpie_0.2.6        glue_1.8.1             
    ##  [55] callr_3.8.0             nlme_3.1-170            GOSemSim_2.38.3        
    ##  [58] grid_4.6.1              cluster_2.1.8.2         reshape2_1.4.5         
    ##  [61] gtable_0.3.6            tzdb_0.5.0              hms_1.1.4              
    ##  [64] XVector_0.52.0          pillar_1.11.1           yulab.utils_0.2.4      
    ##  [67] splines_4.6.1           tweenr_2.0.3            treeio_1.36.1          
    ##  [70] lattice_0.22-9          bit_4.6.0               tidyselect_1.2.1       
    ##  [73] fontLiberation_0.1.0    GO.db_3.23.1            locfit_1.5-9.12        
    ##  [76] Biostrings_2.80.1       knitr_1.51              fontBitstreamVera_0.1.1
    ##  [79] xfun_0.60               stringi_1.8.7           lazyeval_0.2.3         
    ##  [82] ggfun_0.2.1             yaml_2.3.12             evaluate_1.0.5         
    ##  [85] codetools_0.2-20        qvalue_2.44.0           gdtools_0.5.1          
    ##  [88] ggplotify_0.1.3         cli_3.6.6               systemfonts_1.3.2      
    ##  [91] processx_3.9.0          dichromat_2.0-0.1       Rcpp_1.1.2             
    ##  [94] png_0.1-9               parallel_4.6.1          blob_1.3.0             
    ##  [97] DOSE_4.6.0              tidytree_0.4.8          ggiraph_0.9.6          
    ## [100] enrichit_0.2.0          ggridges_0.5.7          scales_1.4.0           
    ## [103] crayon_1.5.3            rlang_1.3.0             KEGGREST_1.52.2
