Hafta 4 · Melanomda IFN-γ yanıtından sağkalım analizine
================

- [DEG’leri ve yolakları bulduk, şimdi ne
  olacak?](#degleri-ve-yolakları-bulduk-şimdi-ne-olacak)
- [GEPIA2 ile hızlı tarama, UCSC Xena ile özel
  analiz](#gepia2-ile-hızlı-tarama-ucsc-xena-ile-özel-analiz)
- [IFN-γ deneyi tümör mikroçevresinin hangi kısmını
  modelliyor?](#ifn-γ-deneyi-tümör-mikroçevresinin-hangi-kısmını-modelliyor)
- [Çalışma ortamının hazırlanması](#çalışma-ortamının-hazırlanması)
  - [Paketlerin kurulması](#paketlerin-kurulması)
  - [R oturumunun hazırlanması](#r-oturumunun-hazırlanması)
  - [Paketlerin yüklenmesi](#paketlerin-yüklenmesi)
- [İfade matrisine göre yöntem
  seçimi](#i̇fade-matrisine-göre-yöntem-seçimi)
- [Girdi ve örnek eşleştirme](#girdi-ve-örnek-eşleştirme)
- [Örnek kalite kontrolü](#örnek-kalite-kontrolü)
  - [PCA](#pca)
- [Eşleştirilmiş limma analizi](#eşleştirilmiş-limma-analizi)
- [Volcano grafiği](#volcano-grafiği)
- [Hallmark GSEA](#hallmark-gsea)
- [İlk 20 genin ifade ısı haritası](#i̇lk-20-genin-ifade-ısı-haritası)
- [TCGA-SKCM için adaylar](#tcga-skcm-için-adaylar)
  - [İmzadaki genler ne yapıyor?](#i̇mzadaki-genler-ne-yapıyor)
- [TCGA-SKCM kohortu ve veri
  eşleştirme](#tcga-skcm-kohortu-ve-veri-eşleştirme)
- [Cox modeli ve orantılı hazard
  varsayımı](#cox-modeli-ve-orantılı-hazard-varsayımı)
- [Yolak skorları ve sağkalım](#yolak-skorları-ve-sağkalım)
- [Kaplan–Meier eğrisini adım adım
  okuyalım](#kaplanmeier-eğrisini-adım-adım-okuyalım)
- [Medyan kesimi ve 20 genlik imza](#medyan-kesimi-ve-20-genlik-imza)
- [Medyan gruplarında kimler var?](#medyan-gruplarında-kimler-var)
- [İlk 1.000 güne yakınlaşma ve medyan
  sağkalım](#i̇lk-1000-güne-yakınlaşma-ve-medyan-sağkalım)
  - [Grafiğin penceresi ile analiz
    süresi](#grafiğin-penceresi-ile-analiz-süresi)
  - [Medyan sağkalımı eğriden okuma](#medyan-sağkalımı-eğriden-okuma)
- [Klinik değişkenler ve gen ifadesi: forest
  grafiği](#klinik-değişkenler-ve-gen-ifadesi-forest-grafiği)
- [Bulgudan panele ve grup
  projesine](#bulgudan-panele-ve-grup-projesine)

[GSE152755](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE152755)
verisinden sekiz melanom hücre hattının kontrol ve IFN-γ örneklerini
karşılaştırıyoruz. IFN-γ maruziyeti 2–5 hafta sürmüştür. Her hücre hattı
kendi kontrolüyle eşleşir. TNF örnekleri bu karşılaştırmanın dışında
kalır.

## DEG’leri ve yolakları bulduk, şimdi ne olacak?

Bir diferansiyel ifade analizi, hangi genlerin deney koşuluna yanıt
verdiğini gösterir. GSEA veya aşırı temsil analizi (ORA) bu listeyi
biyolojik süreçlerle ilişkilendirir. Bu genlerden bazıları, deney
koşulunu yansıtan birer **aday biyobelirteç** olabilir. Örneğin, tümörde
bağışıklık yanıtını yansıtan bir ifade imzasının hastaların sağkalımıyla
da ilişkili olup olmadığını sorabiliriz.

Üç Petri kabında gözlenen bir yanıt, hastalarda ne olacağını tek başına
göstermez. Bunun için klinik verileri ve takip süresi olan, araştırma
sorumuza uygun bir **hasta kohortu** gerekir. İstatistiksel güç için
hasta sayısı kadar gözlenen olay sayısına, takip süresine ve verilerin
eksiksizliğine de bakarız. TCGA burada hücre hattından hastaya geçiş
için bir referans kohortudur. TCGA’da geliştirdiğimiz bir klinik iddiayı
ayrıca bağımsız bir hasta kohortunda sınarız.

[The Cancer Genome Atlas
(TCGA)](https://www.cancer.gov/ccg/research/genome-sequencing/tcga) 33
kanser türünü kapsayan, genomik, epigenomik, transkriptomik, proteomik
ve klinik veriler içeren bir kaynaktır. Bu derste deri melanomu
kohortunun (SKCM) primer tümör örneklerini kullanıyoruz.

<figure>
<img src="assets/tcga-data-layers.jpg"
alt="TCGA’da hastalara ait farklı veri katmanları" />
<figcaption aria-hidden="true">TCGA’da hastalara ait farklı veri
katmanları</figcaption>
</figure>

Başka hastalıklar ve araştırma soruları için
[GEO](https://www.ncbi.nlm.nih.gov/geo/) ve hastalığa özgü veri
arşivlerinde kohort arayabilirsiniz. Bazı çalışmalar işlenmiş ifade
matrisi sunar. Bazılarında ham okumaları işlemeniz, örnek kimliklerini
eşleştirmeniz ve takip bilgilerini ayrıca düzenlemeniz gerekir. Veriyi
seçerken sonlanımın, örnek tipinin ve ölçümlerin hipotezinize uyduğunu
kontrol edin.

## GEPIA2 ile hızlı tarama, UCSC Xena ile özel analiz

[GEPIA2](http://gepia2.cancer-pku.cn/#index) ile literatürden veya kendi
deneyinizden gelen bir geni ya da gen listesini hızlıca
inceleyebilirsiniz. [Survival
Analysis](http://gepia2.cancer-pku.cn/#survival) ekranında **Gene** veya
**Signatures** seçin, SKCM’yi ekleyin, **Overall Survival** ve
**Median** ayarlarıyla eğriyi çizin. Kullandığınız kanser türünü,
sonlanımı ve eşiği kaydedin. Dersteki R örneğinde primer tümör seçimi ve
skor hesabı farklı olabileceğinden GEPIA2 ile aynı sayıları
beklemiyoruz.

<figure>
<img src="assets/gepia-home.png"
alt="GEPIA2 ana sayfasında tek gen ve çoklu gen analizi" />
<figcaption aria-hidden="true">GEPIA2 ana sayfasında tek gen ve çoklu
gen analizi</figcaption>
</figure>

<figure>
<img src="assets/gepia-survival.png"
alt="GEPIA2 sağkalım ekranında gen veya imza, sonlanım ve medyan seçimi" />
<figcaption aria-hidden="true">GEPIA2 sağkalım ekranında gen veya imza,
sonlanım ve medyan seçimi</figcaption>
</figure>

Yaş, cinsiyet veya evreye göre düzeltme ya da alt grup analizi için
[UCSC Xena](https://xenabrowser.net/datapages/) üzerinden ifade ve
klinik verileri alıp R’da eşleştiriyoruz. **TCGA Hub → TCGA Melanoma
(SKCM)** sayfasında RNA-seq ifadesi, kopya sayısı değişimleri, DNA
metilasyonu ve klinik veriler gibi ayrı veri katmanları bulunur. Bu
uygulama yerel `HiSeqV2.gz`, `SKCM_clinicalMatrix` ve
`SKCM_survival.txt` dosyalarını kullanır. Her katmanın örnek sayısı
farklı olabilir.

<figure>
<img src="assets/xena-cohorts.png"
alt="Xena veri kataloğunda TCGA kohortları ve veri hub’ları" />
<figcaption aria-hidden="true">Xena veri kataloğunda TCGA kohortları ve
veri hub’ları</figcaption>
</figure>

<figure>
<img src="assets/xena-skcm.png"
alt="Xena SKCM sayfasında kopya sayısı, DNA metilasyonu ve RNA-seq" />
<figcaption aria-hidden="true">Xena SKCM sayfasında kopya sayısı, DNA
metilasyonu ve RNA-seq</figcaption>
</figure>

## IFN-γ deneyi tümör mikroçevresinin hangi kısmını modelliyor?

Tümöre giren aktive T hücreleri ve NK hücreleri IFN-γ salgılayabilir.
Melanom hücrelerine kültürde IFN-γ vermek, bağışıklık kaynaklı bu
inflamatuvar sinyale tümör hücrelerinin verdiği yanıtı, çok hücreli
ko-kültüre gerek kalmadan ölçmemizi sağlar. Hasta tümöründe ölçülen
toplu RNA ifadesi ise tümör ve bağışıklık hücrelerinin karışımından
gelebilir. Bu yüzden hastada yüksek imza skoru, tek başına hücre
infiltrasyonunun doğrudan bir ölçümü olarak kullanılamaz.

Analizi yeniden çalıştırmak için [R Markdown kaynak
dosyasını](DE-GSE152755-FPKM.Rmd) açın ve aşağıdaki paketleri kurduktan
sonra **Knit** seçeneğini kullanın.

## Çalışma ortamının hazırlanması

### Paketlerin kurulması

Eksik paketleri kurmak için bu bloğu internet bağlantısı varken elle
çalıştırın. **Knit** sırasında paket kurulumu yapılmaz.

``` r
cran_packages <- c("BiocManager", "knitr", "rmarkdown", "pheatmap", "ggplot2",
                   "ggrepel", "scales", "survival", "survminer")
bioc_packages <- c("limma", "fgsea", "BiocParallel")

missing_cran <- setdiff(cran_packages, rownames(installed.packages()))
if (length(missing_cran) > 0L) {
  install.packages(missing_cran, repos = "https://cloud.r-project.org")
}

missing_bioc <- setdiff(bioc_packages, rownames(installed.packages()))
if (length(missing_bioc) > 0L) {
  BiocManager::install(missing_bioc, ask = FALSE, update = FALSE)
}
```

### R oturumunun hazırlanması

Blokları elle çalıştırırken isterseniz önce çalışma alanını temizleyin.

``` r
rm(list = ls(all.names = TRUE))
invisible(gc())
```

``` r
options(scipen = 999, stringsAsFactors = FALSE)
set.seed(123)
```

### Paketlerin yüklenmesi

``` r
library(knitr)
library(limma)
library(pheatmap)
library(ggplot2)
library(ggrepel)
library(scales)
library(fgsea)
library(BiocParallel)
library(survival)
library(survminer)
```

Ders verileri Rmd dosyasının yanındaki `data/` klasöründen okunur.

## İfade matrisine göre yöntem seçimi

- **Bulk RNA-seq ham gen sayımları.** Cihaz dizileme okumalarını üretir.
  Okumaları genlere atayan sayım adımı, örneğin featureCounts, tam sayı
  matrisi oluşturur. Böyle bir matrisle [Hafta 3’teki DESeq2 iş
  akışını](../../03-Hafta/Ders-Materyalleri/README.md)
  kullanabilirsiniz. DESeq2 kütüphane büyüklüğüne göre düzeltmeyi model
  içinde yapar. [DESeq2
  kılavuzu](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html)
- **Mikrodizi sinyali veya işlenmiş ifade matrisi.** Mikrodizi
  tarayıcısı probların floresans yoğunluğunu ölçer. Normalize edilmiş,
  uygun log ölçeğindeki yoğunluklar ondalıklı olabilir. limma mikrodizi
  analizi için geliştirilmişti ve bugün RNA-seq iş akışlarını da
  destekliyor. Bu derste GEO’nun hazır FPKM değerlerini `log2(FPKM + 1)`
  ölçeğine alıp eşleştirilmiş bir limma modeli kuruyoruz. [limma
  makalesi](https://pmc.ncbi.nlm.nih.gov/articles/PMC4402510/)

Ondalık görmek bir ipucudur. Veri kaydındaki işleme açıklamasından
birimi doğrulayın. Örneğin Salmon’un tahmini sayımları da ondalıklı
olabilir ve `tximport` üzerinden DESeq2’ye aktarılabilir. FPKM’yi
yuvarlamak ham sayımları geri getirmez. FPKM, gen uzunluğuna ve
kütüphane büyüklüğüne göre ölçeklenmiş bir ifade ölçüsüdür.

<img src="figures/ifade-matrisi-semasi-1.png" alt="RNA-seq ham gen sayımları DESeq2'ye, işlenmiş mikrodizi yoğunlukları ve GEO FPKM değerleri limma'ya giden üç örnek akışta gösteriliyor."  />

## Girdi ve örnek eşleştirme

``` r
data_dir <- "data"
output_dir <- Sys.getenv("MELANOMA_OUTPUT_DIR", "melanoma-results")
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)
geo <- readRDS(file.path(data_dir, "GSE152755-FPKM.rds"))
fpkm <- geo$fpkm
samples <- geo$samples
stopifnot(identical(geo$accession, "GSE152755"),
          identical(colnames(fpkm), rownames(samples)),
          nrow(samples) == 16L, all(table(samples$cell_line, samples$treatment) == 1L),
          all(is.finite(fpkm)), all(fpkm >= 0))
knitr::kable(samples)
```

|                 | cell_line | treatment |
|:----------------|:----------|:----------|
| 262_control     | 262       | control   |
| 262_IFNg        | 262       | IFNg      |
| 308_control     | 308       | control   |
| 308_IFNg        | 308       | IFNg      |
| 399_control     | 399       | control   |
| 399_IFNg        | 399       | IFNg      |
| 3998MEL_control | 3998MEL   | control   |
| 3998MEL_IFNg    | 3998MEL   | IFNg      |
| 257A2_control   | 257A2     | control   |
| 257A2_IFNg      | 257A2     | IFNg      |
| 381_control     | 381       | control   |
| 381_IFNg        | 381       | IFNg      |
| 370_control     | 370       | control   |
| 370_IFNg        | 370       | IFNg      |
| 410_control     | 410       | control   |
| 410_IFNg        | 410       | IFNg      |

``` r
expression <- log2(fpkm[rowSums(fpkm >= 1) >= 8, , drop = FALSE] + 1)
```

## Örnek kalite kontrolü

Hafta 3’teki ısı haritasında olduğu gibi örnekleri Pearson korelasyonuna
göre karşılaştırıp `1 − korelasyon` uzaklığıyla kümeliyoruz.

``` r
palette <- colorRampPalette(c("#2166AC", "#F7F7F7", "#B2182B"))(101)
group_colors <- c(control = "#30343B", IFNg = "#A36B00")
annotation_colors <- list(treatment = group_colors)
sample_cor <- cor(expression)
tree <- hclust(as.dist(1 - sample_cor), method = "complete")
cor_min <- min(0.99, floor(100 * min(sample_cor)) / 100)
pheatmap(sample_cor, cluster_rows = tree, cluster_cols = tree,
         annotation_col = samples, annotation_colors = annotation_colors,
         color = palette, breaks = seq(cor_min, 1, length.out = 102),
         display_numbers = TRUE, number_format = "%.2f",
         fontsize_number = 7, angle_col = "45",
         main = "Örnekler arası Pearson korelasyonu")
```

![](figures/sample-qc-1.png)<!-- -->

### PCA

``` r
pca <- prcomp(t(expression))
variance <- 100 * pca$sdev^2 / sum(pca$sdev^2)
scores <- cbind(samples, as.data.frame(pca$x[, 1:2]))
scores$sample <- rownames(scores)
ggplot2::ggplot(scores, ggplot2::aes(PC1, PC2, color = treatment)) +
  ggplot2::geom_line(ggplot2::aes(group = cell_line), color = "grey65") +
  ggplot2::geom_point(size = 3) +
  ggrepel::geom_text_repel(ggplot2::aes(label = sample), seed = 123,
                           show.legend = FALSE) +
  ggplot2::scale_colour_manual(values = group_colors, labels = c("Kontrol", "IFN-γ")) +
  ggplot2::labs(x = sprintf("PC1 (%.1f%%)", variance[1]),
                y = sprintf("PC2 (%.1f%%)", variance[2])) +
  ggplot2::theme_minimal()
```

![](figures/pca-1.png)<!-- -->

## Eşleştirilmiş limma analizi

Model hücre hatları arasındaki temel ifade farklarını hesaba katar.
Pozitif katsayı, IFN-γ grubunda log2(FPKM + 1) ölçeğinde daha yüksek
ifade anlamına gelir. Her gen için en az sekiz örnekte FPKM ≥ 1 koşulunu
uyguladık.

``` r
design <- model.matrix(~ cell_line + treatment, samples)
fit <- eBayes(lmFit(expression, design), trend = TRUE)
result <- topTable(fit, coef = "treatmentIFNg", number = Inf)
result <- data.frame(symbol = rownames(result), result, row.names = NULL)
degs <- subset(result, adj.P.Val < 0.05 & abs(logFC) >= 1)
write.csv(result, file.path(output_dir, "all_genes.csv"), row.names = FALSE)
write.csv(degs, file.path(output_dir, "DEGs.csv"), row.names = FALSE)
cat(nrow(degs), "gen eşikleri geçti.\n")
```

    ## 838 gen eşikleri geçti.

``` r
knitr::kable(head(degs, 10), digits = 3)
```

| symbol  | logFC | AveExpr |      t | P.Value | adj.P.Val |      B |
|:--------|------:|--------:|-------:|--------:|----------:|-------:|
| C1S     | 5.131 |   4.530 | 18.115 |       0 |         0 | 12.157 |
| GBP2    | 5.583 |   4.206 | 17.694 |       0 |         0 | 11.960 |
| WARS    | 4.932 |   8.321 | 16.439 |       0 |         0 | 11.330 |
| GBP1    | 5.334 |   5.049 | 13.695 |       0 |         0 |  9.684 |
| SLC15A3 | 2.395 |   2.201 | 13.554 |       0 |         0 |  9.588 |
| C1R     | 3.824 |   4.726 | 13.374 |       0 |         0 |  9.463 |
| TAP1    | 4.101 |   6.610 | 13.097 |       0 |         0 |  9.267 |
| CLIC2   | 2.925 |   1.766 | 12.801 |       0 |         0 |  9.052 |
| IDO1    | 6.816 |   3.800 | 12.458 |       0 |         0 |  8.794 |
| BATF2   | 3.945 |   3.225 | 12.160 |       0 |         0 |  8.564 |

## Volcano grafiği

``` r
volcano <- transform(result, direction = ifelse(
  adj.P.Val < 0.05 & abs(logFC) >= 1,
  ifelse(logFC > 0, "Artan", "Azalan"), "Eşik dışı"
))
volcano_plot <- ggplot2::ggplot(volcano, ggplot2::aes(logFC, -log10(pmax(adj.P.Val, .Machine$double.xmin)),
                                    color = direction)) +
  ggplot2::geom_point(alpha = 0.55, size = 1.2) +
  ggplot2::geom_vline(xintercept = c(-1, 1), linetype = 2) +
  ggplot2::geom_hline(yintercept = -log10(0.05), linetype = 2) +
  ggplot2::scale_colour_manual(values = c(Azalan = "#2166AC", "Eşik dışı" = "#BDBDBD",
                                            Artan = "#B2182B")) +
  ggplot2::labs(x = "IFN-γ − kontrol (log2 FPKM + 1)",
                y = "−log10(BH düzeltilmiş p)", color = "İfade değişimi") +
  ggplot2::theme_minimal()
volcano_plot
```

![](figures/volcano-1.png)<!-- -->

## Hallmark GSEA

Test edilen tüm genleri limma’nın moderasyonlu t istatistiğine göre
sıralıyoruz. Pozitif NES, yolak genlerinin sıralamanın IFN-γ yönündeki
ucunda biriktiğini gösterir. Hallmark gen setleri yerel RDS dosyasından
okunur.

``` r
hallmark_data <- readRDS(file.path(data_dir, "MSigDB-Hallmark-human.rds"))
hallmark <- hallmark_data$sets
cat("MSigDB sürümü:", hallmark_data$version, "\n")
```

    ## MSigDB sürümü: 2026.1.Hs

``` r
ranks <- sort(setNames(result$t, result$symbol), decreasing = TRUE)
set.seed(42)
enrichment <- as.data.frame(fgsea::fgseaMultilevel(hallmark, ranks,
                                                  minSize = 15, maxSize = 500,
                                                  BPPARAM = BiocParallel::SerialParam()))
```

    ## Warning in prepareStats(stats, scoreType, gseaParam): There are ties in the preranked stats (0.02% of the list).
    ## The order of those tied genes will be arbitrary, which may produce unexpected results.

    ## Warning in fgsea::fgseaMultilevel(hallmark, ranks, minSize = 15, maxSize = 500,
    ## : For some pathways, in reality P-values are less than
    ## 0.00000000000000000000000000000000000000000000000001. You can set the `eps`
    ## argument to zero for better estimation.

``` r
enrichment <- enrichment[order(enrichment$padj), ]
flat <- enrichment
flat$leadingEdge <- vapply(flat$leadingEdge, paste, character(1), collapse = ";")
write.csv(flat, file.path(output_dir, "hallmark_GSEA.csv"), row.names = FALSE)
knitr::kable(head(flat[c("pathway", "NES", "padj", "size")], 10), digits = 3)
```

|     | pathway                            |    NES | padj | size |
|:----|:-----------------------------------|-------:|-----:|-----:|
| 13  | HALLMARK_E2F_TARGETS               | -3.500 |    0 |  198 |
| 27  | HALLMARK_INTERFERON_GAMMA_RESPONSE |  3.890 |    0 |  156 |
| 32  | HALLMARK_MYC_TARGETS_V1            | -3.206 |    0 |  194 |
| 26  | HALLMARK_INTERFERON_ALPHA_RESPONSE |  3.724 |    0 |   88 |
| 18  | HALLMARK_G2M_CHECKPOINT            | -2.961 |    0 |  189 |
| 36  | HALLMARK_OXIDATIVE_PHOSPHORYLATION | -2.784 |    0 |  182 |
| 44  | HALLMARK_TNFA_SIGNALING_VIA_NFKB   |  3.047 |    0 |  160 |
| 33  | HALLMARK_MYC_TARGETS_V2            | -2.566 |    0 |   55 |
| 11  | HALLMARK_COMPLEMENT                |  2.334 |    0 |  126 |
| 2   | HALLMARK_ALLOGRAFT_REJECTION       |  2.333 |    0 |   91 |

``` r
fgsea::plotEnrichment(hallmark[["HALLMARK_INTERFERON_GAMMA_RESPONSE"]], ranks) +
  ggplot2::labs(title = "Hallmark IFN-γ yanıtı") + ggplot2::theme_bw()
```

![](figures/gsea-1.png)<!-- -->

``` r
gsea_terms <- head(enrichment, 10)
gsea_terms$label <- gsub("_", " ", sub("^HALLMARK_", "", gsea_terms$pathway))
ggplot2::ggplot(gsea_terms, ggplot2::aes(NES, reorder(label, NES), colour = padj)) +
  ggplot2::geom_vline(xintercept = 0, linetype = "dashed", colour = "grey55") +
  ggplot2::geom_point(size = 3) +
  ggplot2::scale_colour_gradient(low = "#B2182B", high = "#2166AC",
                                 labels = scales::label_scientific()) +
  ggplot2::labs(title = "Hallmark GSEA", y = NULL, colour = "Düzeltilmiş p") +
  ggplot2::theme_bw()
```

![](figures/gsea-2.png)<!-- -->

## İlk 20 genin ifade ısı haritası

Hafta 3’te olduğu gibi her genin kendi ortalamasını çıkarıyoruz. Renkler
genin örnekler arasındaki göreli ifadesini gösterir.

``` r
top <- head(degs$symbol, 20)
mat <- expression[top, , drop = FALSE]
mat <- sweep(mat, 1, rowMeans(mat), "-")
limit <- max(abs(mat), .Machine$double.eps)
pheatmap(mat, annotation_col = samples, annotation_colors = annotation_colors,
         color = palette, breaks = seq(-limit, limit, length.out = 102),
         fontsize_row = 8, angle_col = "45",
         main = "İlk 20 genin ifadesi\nGen ortalamasından fark (log2 ölçeği)")
```

![](figures/gene-heatmap-1.png)<!-- -->

## TCGA-SKCM için adaylar

IFN-γ Hallmark kümesinin pozitif zenginleşmesine en çok katkı veren
genlerden (leading edge), DE eşiklerini geçen ve ifadesi artan ilk 20
geni moderasyonlu t istatistiğine göre seçiyoruz. Bu uygulamada C1S için
tek gen modeli kurmuyoruz. Sıralamada GEO deneyinin sonuçlarını
kullanıyoruz.

``` r
ifng_pathway <- "HALLMARK_INTERFERON_GAMMA_RESPONSE"
leading_edge <- enrichment$leadingEdge[[match(ifng_pathway, enrichment$pathway)]]
eligible <- subset(degs, symbol %in% leading_edge & logFC > 0 & symbol != "C1S")
shortlist <- head(eligible[order(-eligible$t), c("symbol", "logFC", "adj.P.Val")], 20)
stopifnot(nrow(shortlist) == 20L)
write.csv(shortlist, file.path(output_dir, "TCGA_SKCM_candidates.csv"),
          row.names = FALSE)
knitr::kable(shortlist, digits = 3)
```

|     | symbol | logFC | adj.P.Val |
|:----|:-------|------:|----------:|
| 6   | C1R    | 3.824 |     0.000 |
| 7   | TAP1   | 4.101 |     0.000 |
| 9   | IDO1   | 6.816 |     0.000 |
| 10  | BATF2  | 3.945 |     0.000 |
| 11  | TRIM21 | 1.898 |     0.000 |
| 12  | CIITA  | 4.395 |     0.000 |
| 14  | PARP14 | 2.897 |     0.000 |
| 18  | IRF1   | 4.442 |     0.000 |
| 19  | GBP4   | 4.756 |     0.000 |
| 23  | STAT2  | 2.411 |     0.000 |
| 29  | APOL6  | 3.828 |     0.000 |
| 30  | NLRC5  | 2.720 |     0.000 |
| 33  | ICAM1  | 3.431 |     0.000 |
| 34  | OGFR   | 1.206 |     0.000 |
| 36  | STAT1  | 2.936 |     0.001 |
| 42  | HLA-A  | 2.299 |     0.001 |
| 43  | IL15RA | 1.879 |     0.001 |
| 54  | PML    | 1.409 |     0.001 |
| 55  | ZNFX1  | 1.630 |     0.001 |
| 57  | IFIT3  | 2.885 |     0.001 |

### İmzadaki genler ne yapıyor?

Hallmark IFN-γ yanıtının pozitif zenginleşmesi, hücrelerin verilen IFN-γ
sinyaline beklenen yönde yanıt verdiğini gösteriyor. TNFα/NF-κB ve
kompleman yolaklarının zenginleşmesi, kültürde inflamasyonla ilişkili
bir ifade programının da ortaya çıktığını düşündürüyor.

İmzadan üç örnek gen seçtik. **IRF1** bağışıklık yanıtında gen ifadesini
düzenler. **TAP1**, MHC sınıf I sunumu için peptit taşınmasına yardım
eder. **IDO1**, triptofan yıkımında görev alır ve bağışıklık yanıtını
etkileyebilir. Grafikte bu genlerin IFN-γ sonrası ifade değişimlerini
görüyoruz. [IRF1](https://www.ncbi.nlm.nih.gov/gene/3659) ·
[TAP1](https://medlineplus.gov/genetics/gene/tap1/) ·
[IDO1](https://www.ncbi.nlm.nih.gov/gene/3620)

``` r
example_genes <- c("IRF1", "TAP1", "IDO1")
signature_examples <- subset(volcano, symbol %in% intersect(shortlist$symbol, example_genes))
volcano_plot +
  ggrepel::geom_text_repel(data = signature_examples, ggplot2::aes(label = symbol),
                           colour = "#30343B", seed = 123, size = 4,
                           min.segment.length = 0, box.padding = 0.55)
```

![](figures/signature-volcano-1.png)<!-- -->

## TCGA-SKCM kohortu ve veri eşleştirme

GSE152755 analizinden gelen 20 aday geni, TCGA-SKCM’de genel sağkalımla
ilişkileri açısından inceliyoruz. Ana analizde primer tümör örneklerini
kullanıyoruz. Sonuçlar bu örnek grubuna aittir. Xena HiSeqV2 değerleri
zaten log2 ölçeğindedir.

``` r
xena_dir <- "data/TCGA-SKCM"
output_dir <- Sys.getenv("SKCM_OUTPUT_DIR", "skcm-survival-results")
dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

candidates <- shortlist$symbol
expr <- read.delim(file.path(xena_dir, "HiSeqV2.gz"), check.names = FALSE)
os <- read.delim(file.path(xena_dir, "SKCM_survival.txt"), check.names = FALSE)
clinical <- read.delim(file.path(xena_dir, "SKCM_clinicalMatrix"),
                       na.strings = c("", "NA", "[Not Available]", "[Not Applicable]"))
stopifnot(!anyDuplicated(os$sample), !anyDuplicated(clinical$sampleID))

idx <- match(candidates, expr[[1]])
if (anyNA(idx)) {
  message("Xena matrisinde bulunmayan adaylar: ", paste(candidates[is.na(idx)], collapse = ", "))
}
candidates <- candidates[!is.na(idx)]
stopifnot(length(candidates) == 20L)
values <- as.data.frame(t(expr[idx[!is.na(idx)], -1, drop = FALSE]))
names(values) <- candidates
values$sample <- rownames(values)

clinical_fields <- c("sampleID", "sample_type", "age_at_initial_pathologic_diagnosis",
                     "gender", "weight", "pathologic_stage")
cohort <- merge(os[c("sample", "_PATIENT", "OS", "OS.time")], values, by = "sample")
cohort <- merge(cohort, clinical[clinical_fields], by.x = "sample", by.y = "sampleID")
cohort <- subset(cohort, sample_type == "Primary Tumor" & OS %in% c(0, 1) &
                           is.finite(OS.time) & OS.time >= 0)
stopifnot(nrow(cohort) > 0, !anyNA(cohort[["_PATIENT"]]),
          !anyDuplicated(cohort[["_PATIENT"]]))
stage_group <- ifelse(grepl("^Stage (III|IV)", cohort$pathologic_stage), "III–IV",
                      ifelse(grepl("^Stage I|^I/II NOS$", cohort$pathologic_stage),
                             "I–II", NA_character_))
cohort$stage <- factor(stage_group, levels = c("I–II", "III–IV"))
cohort$sex <- factor(cohort$gender, levels = c("FEMALE", "MALE"))
cat(nrow(cohort), "hasta,", sum(cohort$OS), "ölüm olayı.\n")
```

    ## 103 hasta, 29 ölüm olayı.

## Cox modeli ve orantılı hazard varsayımı

Adayların ifadesini sürekli değişken olarak kullanıyoruz. HR, Xena’nın
log2 ifade ölçeğinde bir birim artışa karşılık gelir. 20 adayın Cox p
değerlerine Benjamini–Hochberg düzeltmesi uyguluyoruz.

``` r
cox_results <- do.call(rbind, lapply(candidates, function(gene) {
  dat <- data.frame(time = cohort$OS.time, event = cohort$OS,
                    expression = cohort[[gene]])
  model <- coxph(Surv(time, event) ~ expression, data = dat)
  stats <- summary(model)
  data.frame(gene = gene, n = model$n, events = model$nevent,
             HR = stats$conf.int[1, "exp(coef)"],
             lower95 = stats$conf.int[1, "lower .95"],
             upper95 = stats$conf.int[1, "upper .95"],
             p = stats$coefficients[1, "Pr(>|z|)"],
             PH_p = cox.zph(model)$table["expression", "p"])
}))
cox_results$padj <- p.adjust(cox_results$p, method = "BH")
knitr::kable(cox_results, digits = 3)
```

| gene   |   n | events |    HR | lower95 | upper95 |     p |  PH_p |  padj |
|:-------|----:|-------:|------:|--------:|--------:|------:|------:|------:|
| C1R    | 103 |     29 | 0.963 |   0.727 |   1.274 | 0.791 | 0.993 | 0.832 |
| TAP1   | 103 |     29 | 0.821 |   0.625 |   1.079 | 0.158 | 0.155 | 0.351 |
| IDO1   | 103 |     29 | 0.867 |   0.740 |   1.015 | 0.076 | 0.183 | 0.252 |
| BATF2  | 103 |     29 | 0.836 |   0.676 |   1.033 | 0.097 | 0.083 | 0.254 |
| TRIM21 | 103 |     29 | 0.806 |   0.548 |   1.184 | 0.271 | 0.059 | 0.393 |
| CIITA  | 103 |     29 | 0.812 |   0.666 |   0.991 | 0.041 | 0.208 | 0.252 |
| PARP14 | 103 |     29 | 0.935 |   0.706 |   1.238 | 0.638 | 0.409 | 0.709 |
| IRF1   | 103 |     29 | 0.762 |   0.589 |   0.986 | 0.039 | 0.224 | 0.252 |
| GBP4   | 103 |     29 | 0.902 |   0.750 |   1.084 | 0.272 | 0.490 | 0.393 |
| STAT2  | 103 |     29 | 1.018 |   0.623 |   1.662 | 0.944 | 0.585 | 0.944 |
| APOL6  | 103 |     29 | 0.790 |   0.596 |   1.048 | 0.102 | 0.147 | 0.254 |
| NLRC5  | 103 |     29 | 0.755 |   0.562 |   1.014 | 0.062 | 0.340 | 0.252 |
| ICAM1  | 103 |     29 | 0.786 |   0.491 |   1.257 | 0.315 | 0.386 | 0.393 |
| OGFR   | 103 |     29 | 0.605 |   0.411 |   0.891 | 0.011 | 0.561 | 0.219 |
| STAT1  | 103 |     29 | 0.856 |   0.634 |   1.157 | 0.311 | 0.098 | 0.393 |
| HLA-A  | 103 |     29 | 0.845 |   0.649 |   1.099 | 0.208 | 0.230 | 0.393 |
| IL15RA | 103 |     29 | 0.827 |   0.591 |   1.155 | 0.265 | 0.285 | 0.393 |
| PML    | 103 |     29 | 0.610 |   0.356 |   1.045 | 0.072 | 0.392 | 0.252 |
| ZNFX1  | 103 |     29 | 0.720 |   0.389 |   1.329 | 0.293 | 0.406 | 0.393 |
| IFIT3  | 103 |     29 | 0.917 |   0.717 |   1.172 | 0.488 | 0.164 | 0.574 |

``` r
write.csv(cox_results, file.path(output_dir, "cox_results.csv"), row.names = FALSE)
```

Hücre hattında IFN-γ yanıtı ile hastalarda sağkalım ilişkisi farklı
sorulardır. Buradaki sonuçlar aday üretir ve bağımsız bir kohortta
doğrulama gerektirir.

## Yolak skorları ve sağkalım

Pozitif NES ve GSEA FDR \< 0.05 ölçütlerini karşılayan ilk üç yolak
IFN-γ deneyinden seçilir. TCGA’da her genin ifadesini hastalar arasında
standartlaştırıp her yolağın leading-edge genlerinin ortalamasını
alıyoruz. HR, yolak skorunda bir standart sapmalık artış içindir. Bu
skor ifade temelli bir özettir.

``` r
score_pathway <- function(pathway) {
  members <- enrichment$leadingEdge[[match(pathway, enrichment$pathway)]]
  genes <- intersect(members, expr[[1]])
  matrix <- as.matrix(expr[match(genes, expr[[1]]), cohort$sample, drop = FALSE])
  valid <- apply(matrix, 1, function(x) all(is.finite(x)) && sd(x) > 0)
  stopifnot(sum(valid) >= 10)
  score <- as.numeric(scale(rowMeans(scale(t(matrix[valid, , drop = FALSE])))))
  transform(cohort, score = score, genes_used = sum(valid))
}
selected <- head(subset(enrichment, NES > 0 & padj < 0.05)$pathway, 3)
pathway_results <- lapply(selected, function(pathway) {
  dat <- score_pathway(pathway)
  mod <- coxph(Surv(OS.time, OS) ~ score, data = dat)
  ci <- exp(confint(mod))[1, ]
  data.frame(pathway, genes_used = dat$genes_used[1], n = mod$n, events = mod$nevent,
             HR = exp(unname(coef(mod))), lower95 = unname(ci[1]),
             upper95 = unname(ci[2]), p = summary(mod)$coefficients[1, "Pr(>|z|)"],
             PH_p = cox.zph(mod)$table["score", "p"])
})
if (length(pathway_results)) {
  pathway_results <- do.call(rbind, pathway_results)
  pathway_results$padj <- p.adjust(pathway_results$p, "BH")
  write.csv(pathway_results, file.path(output_dir, "pathway_cox.csv"), row.names = FALSE)
  knitr::kable(pathway_results, digits = 3)
} else {
  cat("Pozitif GSEA eşiğini geçen yolak bulunamadı.")
}
```

| pathway | genes_used | n | events | HR | lower95 | upper95 | p | PH_p | padj |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HALLMARK_INTERFERON_GAMMA_RESPONSE | 94 | 103 | 29 | 0.743 | 0.503 | 1.097 | 0.135 | 0.134 | 0.212 |
| HALLMARK_INTERFERON_ALPHA_RESPONSE | 62 | 103 | 29 | 0.786 | 0.539 | 1.147 | 0.212 | 0.115 | 0.212 |
| HALLMARK_TNFA_SIGNALING_VIA_NFKB | 87 | 103 | 29 | 0.784 | 0.555 | 1.108 | 0.168 | 0.574 | 0.212 |

## Kaplan–Meier eğrisini adım adım okuyalım

1.  **Basamak aşağı iner.** O anda tanımladığımız olay gözlenmiştir.
    Genel sağkalımda olay herhangi bir nedenden ölümdür. Nükse kadar
    geçen süreyi inceliyorsak olay, protokolde tanımlandığı biçimde nüks
    olabilir.
2.  **Dikey çentik (\|) sağ sansürdür.** Hasta o ana kadar olaysız
    izlenmiştir. Çalışmanın bitmesi veya takibin kesilmesi nedeniyle
    sonraki durumu bilinmez. Çentik eğriyi düşürmez.
3.  **Risk tablosu** her zaman noktasında hâlâ takipte ve olaysız olan
    hasta sayısını gösterir. Olaylar ve sansürler sonraki risk kümesini
    küçültür.

![](figures/km-okuma-semasi-1.png)<!-- -->

## Medyan kesimi ve 20 genlik imza

Sınıftaki öğrencileri sınav notuna göre küçükten büyüğe sıraladığınızı
düşünün. Ortadaki çizgi sınıfı ikiye böler. Bu örnekte not yerine her
hastanın imza skoru kullanılır. Önce 20 genin her birini hastalar
arasında standartlaştırır, sonra hasta başına ortalamasını alırız. Cox
modelinde bir birim, son skorun bir standart sapmasına karşılık gelir.

![](figures/medyan-semasi-1.png)<!-- -->

Kaplan–Meier çiziminde tüm kohortun medyanını tek eşik olarak
kullanıyoruz. Medyanla eşit skorlar düşük gruba girer. Cox modelinde
skor süreklidir. Yaş, cinsiyet ve evreyi aynı modele dahil ederiz.
`cox.zph()` tablosu, orantılı hazard varsayımını değerlendirmek için
kullanılır.

``` r
signature_matrix <- as.matrix(cohort[candidates])
stopifnot(all(is.finite(signature_matrix)), all(apply(signature_matrix, 2, sd) > 0))
km_data <- transform(cohort, score = as.numeric(scale(rowMeans(scale(signature_matrix)))))
km_data$group <- factor(ifelse(km_data$score > median(km_data$score),
                              "Yüksek", "Düşük"), levels = c("Düşük", "Yüksek"))
model_data <- subset(km_data, complete.cases(age_at_initial_pathologic_diagnosis, sex, stage))
adjusted <- coxph(Surv(OS.time, OS) ~ score + I(age_at_initial_pathologic_diagnosis / 10) +
                    sex + stage, data = model_data)
print(summary(adjusted))
```

    ## Call:
    ## coxph(formula = Surv(OS.time, OS) ~ score + I(age_at_initial_pathologic_diagnosis/10) + 
    ##     sex + stage, data = model_data)
    ## 
    ##   n= 99, number of events= 27 
    ## 
    ##                                               coef exp(coef) se(coef)      z
    ## score                                     -0.33702   0.71390  0.20252 -1.664
    ## I(age_at_initial_pathologic_diagnosis/10)  0.04494   1.04597  0.14579  0.308
    ## sexMALE                                    0.17047   1.18586  0.40764  0.418
    ## stageIII–IV                                0.78939   2.20205  0.40113  1.968
    ##                                           Pr(>|z|)  
    ## score                                       0.0961 .
    ## I(age_at_initial_pathologic_diagnosis/10)   0.7579  
    ## sexMALE                                     0.6758  
    ## stageIII–IV                                 0.0491 *
    ## ---
    ## Signif. codes:  0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1
    ## 
    ##                                           exp(coef) exp(-coef) lower .95
    ## score                                        0.7139     1.4008    0.4800
    ## I(age_at_initial_pathologic_diagnosis/10)    1.0460     0.9561    0.7860
    ## sexMALE                                      1.1859     0.8433    0.5334
    ## stageIII–IV                                  2.2021     0.4541    1.0032
    ##                                           upper .95
    ## score                                         1.062
    ## I(age_at_initial_pathologic_diagnosis/10)     1.392
    ## sexMALE                                       2.636
    ## stageIII–IV                                   4.834
    ## 
    ## Concordance= 0.652  (se = 0.056 )
    ## Likelihood ratio test= 7.31  on 4 df,   p=0.1
    ## Wald test            = 7.15  on 4 df,   p=0.1
    ## Score (logrank) test = 7.45  on 4 df,   p=0.1

``` r
ph <- cox.zph(adjusted)
print(ph)
```

    ##                                           chisq df     p
    ## score                                     0.885  1 0.347
    ## I(age_at_initial_pathologic_diagnosis/10) 1.291  1 0.256
    ## sex                                       0.828  1 0.363
    ## stage                                     2.983  1 0.084
    ## GLOBAL                                    5.995  4 0.199

## Medyan gruplarında kimler var?

GEPIA’da bir geni hızlıca `top 50%` ve `bottom 50%` olarak ayırıp
Kaplan–Meier grafiği çizmek, keşif için kullanışlı bir başlangıçtır.
Ancak bu karşılaştırma yaş, cinsiyet veya evre gibi değişkenleri hesaba
katmaz. Aşağıdaki grafik aynı fikri gösterir; sonraki grafikler ise
IFN-γ skorunu evre ve cinsiyet alt gruplarında aynı medyan kesimiyle
inceler. Küçük bir log-rank p değeri görsek bile yüksek ve düşük skor
gruplarındaki evre, yaş ve cinsiyet dağılımlarını ayrıca incelememiz
gerekir. Aşağıdaki çapraz tablo cinsiyet dağılımını gösterir. Alt grup
eğrileri ve düzeltilmiş model farklı sorulara cevap verir.

``` r
km_plot <- function(dat, title, palette = unname(group_colors),
                    end_day = max(km_data$OS.time), tick_days = 500) {
  fit <- survfit(Surv(OS.time, OS) ~ group, data = dat)
  ggsurvplot(fit, data = dat, risk.table = TRUE, conf.int = TRUE,
             pval = TRUE, palette = palette, ggtheme = theme_minimal(),
             title = title, legend.title = "İmza skoru", legend.labs = levels(dat$group),
             xlim = c(0, end_day), break.time.by = tick_days,
             xlab = "Gün", ylab = "Genel sağkalım olasılığı")
}

# 1. GEPIA-benzeri, düzeltilmemiş top-vs-bottom karşılaştırması.
print(km_plot(km_data, "20 genlik IFN-γ imzası · tüm primer tümörler"))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

![](figures/survival-subgroups-1.png)<!-- -->

``` r
# 2. Evre bilinen hastalarda aynı karşılaştırma.
print(km_plot(subset(km_data, stage == "I–II"), "20 genlik IFN-γ imzası · evre I–II"))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

![](figures/survival-subgroups-2.png)<!-- -->

``` r
print(km_plot(subset(km_data, stage == "III–IV"), "20 genlik IFN-γ imzası · evre III–IV"))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

![](figures/survival-subgroups-3.png)<!-- -->

``` r
# 3. Cinsiyete göre ayrı paneller: bu bir etkileşim testi değildir;
#    yalnızca görsel bir alt grup incelemesidir.
women <- subset(km_data, sex == "FEMALE")
men <- subset(km_data, sex == "MALE")
print(km_plot(women, "20 genlik IFN-γ imzası · kadınlar"))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

![](figures/survival-subgroups-4.png)<!-- -->

``` r
print(km_plot(men, "20 genlik IFN-γ imzası · erkekler"))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

![](figures/survival-subgroups-5.png)<!-- -->

``` r
group_balance <- with(km_data, table(sex, group))
knitr::kable(group_balance)
```

|        | Düşük | Yüksek |
|:-------|------:|-------:|
| FEMALE |    19 |     23 |
| MALE   |    33 |     28 |

``` r
logrank_p <- function(dat) {
  test <- survdiff(Surv(OS.time, OS) ~ group, data = dat)
  pchisq(test$chisq, df = 1, lower.tail = FALSE)
}
km_summary <- data.frame(
  grup = c("Tümü", "Kadınlar", "Erkekler"),
  n = c(nrow(km_data), nrow(women), nrow(men)),
  olay = c(sum(km_data$OS), sum(women$OS), sum(men$OS)),
  p = vapply(list(km_data, women, men), logrank_p, numeric(1))
)
knitr::kable(km_summary, digits = 3)
```

| grup     |   n | olay |     p |
|:---------|----:|-----:|------:|
| Tümü     | 103 |   29 | 0.290 |
| Kadınlar |  42 |   11 | 0.096 |
| Erkekler |  61 |   18 | 0.646 |

``` r
write.csv(km_summary, file.path(output_dir, "signature_km.csv"), row.names = FALSE)
```

Alt grup grafiklerinde örnek sayısı azalacağı için güven aralıkları
genişleyebilir. Bu grafikler tek başına kesin bir sonuç veya etkileşim
kanıtı değildir. Etkileşimi formal olarak test etmek için Cox modeline
`score * stage` veya `score * sex` terimi eklenebilir.

``` r
interaction_models <- list()
if (sum(complete.cases(km_data[, c("score", "stage")])) >= 20) {
  interaction_models$stage <- coxph(Surv(OS.time, OS) ~ score * stage +
                                      age_at_initial_pathologic_diagnosis,
                                    data = km_data)
}
if (sum(complete.cases(km_data[, c("score", "gender")])) >= 20) {
  interaction_models$sex <- update(adjusted, . ~ . + score:sex)
}
if (length(interaction_models)) {
  interaction_table <- do.call(rbind, lapply(names(interaction_models), function(nm) {
    sm <- summary(interaction_models[[nm]])
    terms <- grep(":", rownames(sm$coefficients), value = TRUE)
    if (!length(terms)) return(NULL)
    data.frame(model = nm, term = terms,
               HR = sm$conf.int[terms, "exp(coef)"],
               p = sm$coefficients[terms, "Pr(>|z|)"])
  }))
  if (!is.null(interaction_table)) {
    write.csv(interaction_table, file.path(output_dir, "signature_interactions.csv"),
              row.names = FALSE)
    print(knitr::kable(interaction_table, digits = 3))
  }
}
```

| model | term              |    HR |    p |
|:------|:------------------|------:|-----:|
| stage | score:stageIII–IV | 1.533 | 0.30 |
| sex   | score:sexMALE     | 1.833 | 0.17 |

## İlk 1.000 güne yakınlaşma ve medyan sağkalım

### Grafiğin penceresi ile analiz süresi

Yukarıdaki kadın alt grubu grafiği bütün takip süresini gösteriyor. İlk
500 veya 1.000 güne yakınlaşmak, olayların yoğunlaştığı dönemi ve
eğrilerin ne zaman ayrıldığını daha okunur kılabilir. Aşağıdaki grafikte
`xlim` yalnızca görünümü değiştirir. Kaplan–Meier tahmini, risk kümesi
hesabı ve log-rank p değeri aynı takip verisine dayanır.

``` r
print(km_plot(women, "Kadınlar · ilk 1.000 günün görünümü",
              end_day = 1000, tick_days = 250))
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

<img src="figures/km-yakinlasma-1.png" alt="Kadın alt grubu için Kaplan–Meier grafiğinin ilk 1.000 güne yakınlaştırılmış hali. Log-rank p değeri tam takiptekiyle aynı."  />

Araştırma sorusu özellikle **ilk 1.000 gündeki sağkalım** ise süreyi
analizden önce gerekçelendirin. Bu örnekte 1.000. günden sonra
gerçekleşen ölümler o tarihte sağ sansürlenir. İlk 1.000 günde gözlenen
olaylar ve daha erken sansürler korunur. Bu durumda yeniden hesaplanan p
değeri farklı olabilir çünkü testin sorduğu zaman aralığı değişmiştir.
Birkaç kesim noktasını denedikten sonra en küçük p değerini seçmek,
rastlantısal bir ayrımı güçlü bir bulgu gibi gösterebilir.

``` r
end_day <- 1000
women_1000 <- transform(women,
                        OS = as.integer(OS == 1 & OS.time <= end_day),
                        OS.time = pmin(OS.time, end_day))
knitr::kable(data.frame(
  Takip = c("Tam takip", "1.000 günde idari sansür"),
  Olay = c(sum(women$OS), sum(women_1000$OS)),
  log_rank_p = c(logrank_p(women), logrank_p(women_1000))
), digits = 3)
```

| Takip                    | Olay | log_rank_p |
|:-------------------------|-----:|-----------:|
| Tam takip                |   11 |      0.096 |
| 1.000 günde idari sansür |   11 |      0.096 |

### Medyan sağkalımı eğriden okuma

Y ekseninde %50’den yatay ilerleyin. Eğrinin bu düzeye ulaştığı yerden x
eksenine inerek medyan sağkalım süresini okuyun. Kaplan–Meier eğrisi
takip boyunca %50’nin üzerinde kalırsa medyan için **ulaşılmadı** yazın.
Tabloda hesaplanamayan güven aralığı sınırları `NA` olarak görünür.
Medyan, eğrinin bir özetidir. Log-rank testi ise eğrileri takip boyunca
karşılaştırır. [R survival
kılavuzu](https://cloud.r-project.org/web/packages/survival/refman/survival.html)

``` r
women_fit <- survfit(Surv(OS.time, OS) ~ group, data = women)
median_table <- surv_median(women_fit)
median_plot <- ggsurvplot(women_fit, data = women,
                          surv.median.line = "hv", risk.table = TRUE,
                          legend.title = "İmza skoru", legend.labs = levels(women$group),
                          palette = unname(group_colors), ggtheme = theme_minimal(),
                          title = "Kadınlar · sağkalım eğrisi %50'ye ne zaman ulaşıyor?",
                          xlab = "Gün", ylab = "Genel sağkalım olasılığı")
print(median_plot)
```

    ## Ignoring unknown labels:
    ## • colour : "İmza skoru"

<img src="figures/km-medyan-sagkalim-1.png" alt="Kadınların Kaplan–Meier eğrisinde yüzde 50 çizgisi ve ulaşılan medyanı gün eksenine yansıtan dikey çizgi."  />

``` r
knitr::kable(data.frame(
  Grup = sub("^group=", "", median_table$strata),
  `Medyan (gün)` = ifelse(is.na(median_table$median), "Ulaşılmadı",
                          format(round(median_table$median, 1), trim = TRUE)),
  `%95 GA alt` = median_table$lower,
  `%95 GA üst` = median_table$upper,
  check.names = FALSE
), digits = 1)
```

| Grup   | Medyan (gün) | %95 GA alt | %95 GA üst |
|:-------|:-------------|-----------:|-----------:|
| Düşük  | 636          |        393 |         NA |
| Yüksek | Ulaşılmadı   |        721 |         NA |

## Klinik değişkenler ve gen ifadesi: forest grafiği

1.  Ortadaki dikey çizgi **HR = 1** referansıdır. Nokta veya kare,
    modelin tahmin ettiği hazard oranını gösterir.
2.  Nokta **sağdaysa** olayın anlık hızı daha yüksek, **soldaysa** daha
    düşüktür. Genel sağkalım modelinde olay ölümdür. Nüks modelinde aynı
    okuma nüks için yapılır.
3.  Yatay çizgi **%95 güven aralığıdır**. Dar aralık daha hassas tahmin
    anlamına gelir. Aralık 1’i kapsıyorsa HR = 1 de verilerle uyumludur.
    Tahminin büyüklüğünü ve belirsizliğini birlikte okuyun.

![](figures/forest-okuma-semasi-1.png)<!-- -->

İlk panelde yaş (10 yıl), cinsiyet, ağırlık (1 standart sapma) ve
patolojik evre aynı Cox modeline girer. İkinci panelde her gen için ayrı
bir model kurulur ve yaş ile evreye göre düzeltme yapılır. Gen etkileri
bir standart sapmalık ifade artışı içindir. Modeller eksiksiz gözlemleri
kullanır. Grafikte her tahmin için hasta ve olay sayısı gösterilir.
Ağırlığın ölçüm zamanı doğrulanmadığından ilişkisini keşif amaçlı
yorumlayın.

``` r
clinical_cohort <- transform(cohort, age10 = age_at_initial_pathologic_diagnosis / 10,
                            weight = suppressWarnings(as.numeric(weight)))
clinical_data <- subset(clinical_cohort, complete.cases(age10, sex, weight, stage))
clinical_data$weight_sd <- as.numeric(scale(clinical_data$weight))
clinical_model <- coxph(Surv(OS.time, OS) ~ age10 + sex + weight_sd + stage,
                        data = clinical_data)
print(cox.zph(clinical_model))
```

    ##              chisq df    p
    ## age10     1.386739  1 0.24
    ## sex       0.000112  1 0.99
    ## weight_sd 0.187934  1 0.66
    ## stage     1.014483  1 0.31
    ## GLOBAL    2.624288  4 0.62

``` r
forest_rows <- function(model, terms, labels, panel) {
  ci <- exp(confint(model))[terms, , drop = FALSE]
  data.frame(term = labels, panel = panel, n = model$n, events = model$nevent,
             HR = exp(unname(coef(model)[terms])), lower = ci[, 1], upper = ci[, 2])
}
clinical_rows <- forest_rows(clinical_model, names(coef(clinical_model)),
                             c("Yaş (10 yıl)", "Erkek / kadın", "Ağırlık (1 SS)",
                               "Evre III–IV / I–II"), "Klinik model")
gene_rows <- lapply(candidates, function(gene) {
  dat <- clinical_cohort
  dat$expression <- dat[[gene]]
  dat <- subset(dat, complete.cases(age10, stage, expression))
  dat$expression <- as.numeric(scale(dat$expression))
  model <- coxph(Surv(OS.time, OS) ~ expression + age10 + stage, data = dat)
  forest_rows(model, "expression", gene, "Gen ifadesi · yaş ve evreye göre düzeltilmiş")
})
forest <- rbind(clinical_rows, do.call(rbind, gene_rows))
write.csv(forest, file.path(output_dir, "clinical_gene_forest.csv"), row.names = FALSE)
forest$label <- sprintf("%s  (n=%d, olay=%d)", forest$term, forest$n, forest$events)
forest$label <- factor(forest$label, levels = rev(unique(forest$label)))
forest$panel <- factor(forest$panel, levels = unique(forest$panel))
ggplot2::ggplot(forest, ggplot2::aes(x = HR, y = label, colour = panel)) +
  ggplot2::geom_vline(xintercept = 1, linetype = "dashed", colour = "grey55") +
  ggplot2::geom_errorbar(ggplot2::aes(xmin = lower, xmax = upper),
                         orientation = "y", width = 0.15) +
  ggplot2::geom_point(size = 3) +
  ggplot2::facet_grid(panel ~ ., scales = "free_y", space = "free_y", switch = "y") +
  ggplot2::scale_colour_manual(values = unname(group_colors), guide = "none") +
  ggplot2::scale_x_log10() +
  ggplot2::labs(x = "Hazard oranı (%95 GA)", y = NULL) +
  ggplot2::theme_minimal()
```

![](figures/forest-1.png)<!-- -->

## Bulgudan panele ve grup projesine

20 genlik imza için log-rank p değeri tüm grupta 0.290, kadınlarda 0.096
ve erkeklerde 0.646. Kadınlardaki eğriler daha belirgin ayrılıyor. Kadın
grubunda yalnızca 11 ölüm gözlendi ve yaş ve evreyi de içeren Cox
modelinde skor × cinsiyet etkileşiminin p değeri 0.170. Bu görünüm,
imzanın farklı gruplarda farklı performans gösterebileceği hipotezini
doğuruyor. Cinsiyete özgü prognostik performansı sınamak için daha fazla
olayı olan bağımsız bir melanom kohortu gerekir.

Yeni bir imzayı yayımlanmış bir biyobelirteçle karşılaştırırken önce
aynı kohortu, sonlanımı ve gruplama kuralını kullanarak Kaplan–Meier
eğrilerine bakın. Log-rank p değeri gruplar arası ayrışmayı sınar.
Klinik modelin üzerine ne kadar öngörü kattığını görmek için bağımsız
veride C-indeksi, belirli bir zamandaki öngörü başarısı ve kalibrasyon
gibi ölçüleri karşılaştırın. Bir imzanın genel sağkalımla ilişkisi
prognostik bir bulgudur. İlaç direnci iddiasını sınamak için ilgili
tedavinin ve yanıt veya direnç bilgisinin kayıtlı olduğu bir kohort
gerekir.

Forest grafiği, bir imzada hangi genlerin önceliklendirilebileceğini tek
bakışta değerlendirmenizi sağlar. GEPIA’da genleri tek tek çıkarıp skoru
yeniden hesaplamaya başlamadan önce yönü, HR’ı ve güven aralığını
karşılaştırın. Her satır ayrı bir Cox modelinden gelir. Bir genin ayrı
modeldeki ilişkisi, imza içinde diğer genlerin üzerine ne kadar bilgi
kattığını ölçmez. Daha küçük ve düşük maliyetli bir qPCR paneli
geliştirmek isterseniz, az genli modeli oluşturup tam imzayla bağımsız
veride karşılaştırın.

Grup projenizde şu sırayı izleyin:

1.  Bir biyolojik soru ve uygun bir keşif veri seti seçin.
    Karşılaştırmayı, örnekleri ve biyolojik replikaları tanımlayın.
2.  Kalite kontrolü, DE ve GSEA veya ORA ile adayları belirleyin. Gen
    listesini, skor tarifini ve test edeceğiniz sonlanımı kaydedin.
3.  Ölçümleri ve takip bilgisi hipotezinize uyan bir hasta kohortu
    arayın. Bir bağımsız doğrulama kohortu seçebiliyorsanız aynı imzayı
    ve analiz kurallarını orada sınayın.
4.  Önce hızlı Kaplan–Meier taramasını, ardından klinik değişkenlere
    göre düzeltilmiş Cox modelini sunun. Her karşılaştırmada hasta ve
    olay sayısını, HR’ı ve güven aralığını gösterin. Alt grup farkı
    hipoteziniz varsa etkileşim terimini ayrı değerlendirin.
5.  Sunumu deneyin neyi modellediğiyle başlatın. Bulguların hangi
    hipotezi desteklediğini, hangi sonuçların belirsiz kaldığını ve
    neyin doğrulanması gerektiğini açıklayın.

**Sunumu sade ve etkili hazırlayın.** Her slaytta tek ana mesaj ve
okunabilir bir grafik hedefleyin. Yapay zekâyı sunum akışını planlamak,
grafikleri yorumlamaya yardımcı olmak ve kendi açıklamanızı gözden
geçirmek için kullanabilirsiniz. Son slaytları ve anlatımı grubunuz
hazırlamalı. Yapay zekâya hazır sunum ürettirip teslim etmeyin. Jüri,
sunumun açıklığını ve grubun figürleri kendi sözleriyle açıklamasını
puanlar. [Grup projesi ve puanlama](../Odevler/README.md)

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
    ## [1] stats     graphics  grDevices utils     datasets  methods   base     
    ## 
    ## other attached packages:
    ##  [1] survminer_0.5.2     ggpubr_1.0.0        survival_3.8-9     
    ##  [4] BiocParallel_1.46.0 fgsea_1.38.0        scales_1.4.0       
    ##  [7] ggrepel_0.9.8       ggplot2_4.0.3       pheatmap_1.0.13    
    ## [10] limma_3.68.4        knitr_1.51         
    ## 
    ## loaded via a namespace (and not attached):
    ##  [1] tidyr_1.3.2        generics_0.1.4     xml2_1.6.0         rstatix_1.0.0     
    ##  [5] lattice_0.22-9     digest_0.6.39      magrittr_2.0.5     evaluate_1.0.5    
    ##  [9] grid_4.6.1         RColorBrewer_1.1-3 fastmap_1.2.0      Matrix_1.7-5      
    ## [13] backports_1.5.1    Formula_1.2-5      ggtext_0.1.2       gridExtra_2.3.1   
    ## [17] purrr_1.2.2        codetools_0.2-20   abind_1.4-8        cli_3.6.6         
    ## [21] rlang_1.3.0        cowplot_1.2.0      splines_4.6.1      withr_3.0.3       
    ## [25] yaml_2.3.12        otel_0.2.0         tools_4.6.1        parallel_4.6.1    
    ## [29] ggsignif_0.6.4     dplyr_1.2.1        fastmatch_1.1-8    broom_1.0.13      
    ## [33] vctrs_0.7.3        R6_2.6.1           lifecycle_1.0.5    car_3.1-5         
    ## [37] pkgconfig_2.0.3    pillar_1.11.1      gtable_0.3.6       glue_1.8.1        
    ## [41] data.table_1.18.4  Rcpp_1.1.2         statmod_1.5.2      xfun_0.60         
    ## [45] tibble_3.3.1       tidyselect_1.2.1   dichromat_2.0-0.1  farver_2.1.2      
    ## [49] htmltools_0.5.9    labeling_0.4.3     carData_3.0-6      rmarkdown_2.31    
    ## [53] compiler_4.6.1     S7_0.2.2           gridtext_0.1.6
