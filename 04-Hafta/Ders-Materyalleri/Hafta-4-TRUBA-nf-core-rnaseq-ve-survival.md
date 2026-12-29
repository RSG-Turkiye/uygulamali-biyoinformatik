# Hafta 4 — TRUBA üzerinde uçtan uca RNA-seq analizi

Bu son derste öğrenciler, kamuya açık bir RNA-seq çalışmasını SRA/GEO'dan
başlatıp TRUBA üzerinde ham okumalardan gen sayımlarına kadar işleyecek, ardından
RStudio'da diferansiyel ifade ve aday genlerin sağkalım analizini yapacaktır.

## Dersin ana sorusu

Bir kanser hücre hattında hedeflenen bir genin baskılanması, diğer genlerin ifade
profilini nasıl değiştirir ve bu değişen genlerden bazıları TCGA hastalarında
sağkalım ile ilişkili midir?

Bu soru iki farklı kanıt türünü bir araya getirir:

1. **Deneysel karşılaştırma:** RNA-seq ve DESeq2 ile `DANCR knockdown` ve
   `kontrol` gruplarını karşılaştırma.
2. **Klinik ilişki:** Aday genlerin TCGA'daki ifade düzeyleri ile hasta sağkalımı
   arasındaki ilişkiyi GEPIA ve yerel Cox orantılı riskler modeliyle inceleme.

> Bu analiz, hücre hattındaki nedensel bir deney ile hastalardaki prognostik
> ilişkiyi aynı şey olarak yorumlamaz. Sonuçlar hipotez üretir; klinik nedensellik
> göstermez.

## TRUBA kurulum ve çalıştırma sırası

Bu bölüm, analizde kullanılacak yazılımları kurar ve iki pipeline'ın hangi sırayla
çalıştırılacağını gösterir. Aşağıdaki komutlar login düğümünde kısa kurulum ve
kontrol için kullanılabilir; indirme, FASTQ dönüştürme ve hizalama işleri Slurm
üzerinden gönderilmelidir. TRUBA'da hem `srun` hem de `sbatch` komutlarını
`/arf/scratch` altında bir dizinden çalıştırın.

### 1. Kalıcı ve geçici klasörleri ayırın

`/arf/home` sonuçları ve betikleri saklamak için, `/arf/scratch` ise geçici
dosyalar, Nextflow work directory ve container cache için kullanılır.

```bash
mkdir -p /arf/home/$USER/isim_soyisim/gen_hizalama/input
mkdir -p /arf/scratch/$USER/{nf_work_fetcher,nf_work_rnaseq,apptainer_cache,logs}

cd /arf/home/$USER/isim_soyisim/gen_hizalama
pwd
```

Bu README ile birlikte verilen dört dosyayı aynı proje klasörüne kopyalayın:

```bash
cp 1_nf_fetch.slurm 2_nf_rnaseq.slurm run_fetch.config run_rnaseq.config \
  /arf/home/$USER/isim_soyisim/gen_hizalama/
chmod u+x /arf/home/$USER/isim_soyisim/gen_hizalama/*.slurm
```

`EGITIM_HESABI`, `isim_soyisim` ve e-posta yer tutucularını kendi bilgilerinizle
değiştirin. Önce dosyaların yollarını kontrol edin:

```bash
ls -l /arf/home/$USER/isim_soyisim/gen_hizalama
```

### 2. Java, Nextflow, nf-core ve Apptainer kontrolü

Nextflow Java gerektirir. TRUBA'da modül adını önce arayın, sonra Java 17'yi
yükleyin:

```bash
avci java
module load lib/java/jdk-17
java -version
```

Nextflow kurulu değilse kullanıcı alanına kurun:

```bash
mkdir -p "$HOME/bin"
curl -s https://get.nextflow.io | bash
chmod +x nextflow
mv nextflow "$HOME/bin/nextflow"
export PATH="$HOME/bin:$PATH"
nextflow info
```

`nf-core` komut satırı aracını kullanıcı alanına kurun. Kurulum daha önce
yapıldıysa yalnızca sürümü kontrol edin:

```bash
python3 -m pip install --user pipx
export PATH="$HOME/.local/bin:$PATH"
python3 -m pipx install nf-core
nf-core --version
```

If `pipx` reports that `$HOME/.local/bin` is already in `PATH`, no further
action is needed. If `nf-core --version` prints a version number, the
installation is successful. A message saying that a newer `nf-core/tools`
release is available is informational and does not indicate a failed
installation.

Container motorunu kontrol edin:

```bash
apptainer --version
```

Kurulumları compute node üzerinde de doğrulamak için kısa bir etkileşimli debug
oturumu açabilirsiniz:

```bash
cd /arf/scratch/$USER

srun -p debug -N 1 -n 1 -c 1 -A EGITIM_HESABI --time=00:15:00 --pty /usr/bin/bash -i

module load lib/java/jdk-17
export PATH="$HOME/bin:$HOME/.local/bin:$PATH"
nextflow info
apptainer --version
exit
```

TRUBA interactive jobs must be launched from `/arf/scratch` (or a directory
under it). Do not run the `srun` command while your current directory is under
`/arf/home`. If `srun` prints a message such as `Lutfen islerinizi
/arf/scratch/ dizini altinda calistiriniz`, the allocation was rejected and no
compute-node shell was opened. In that case, commands typed afterward still run
on the login node; return to the prompt, change directory to scratch, and retry.

### 3. Girdi dosyasını hazırlayın

`nf-core/fetchngs` için tek sütunlu bir CSV oluşturun. Bu derste GEO kaydının
tamamını vermek yerine GEO metadatasından seçtiğiniz altı **SRA erişim kodunu**
verin: üç kontrol ve üç knockdown örneği. Böylece hem deney tasarımı açık olur
hem de debug düğümünde gereksiz örnekler indirilmez.

Bu derste kullanılacak başlangıç dosyaları [`truba/input/sample_sra.csv`](truba/input/sample_sra.csv)
ve [`truba/input/sample_metadata.tsv`](truba/input/sample_metadata.tsv) olarak
verilmiştir. İlk dosya altı SRA run accession'ını, ikinci dosya ise
örneklerin deney gruplarını içerir.

Önce GEO kaydının `SRA Run Selector`/metadatasından örnek başlıklarını ve
gerekiyorsa SRX kayıtlarına bağlı SRR kodlarını doğrulayın. Kontrol ve knockdown
örneklerini eşleştirdikten sonra seçtiğiniz altı accession'ı `sample_sra.csv`
içinde kullanın:

```bash
cp truba/input/sample_sra.csv \
  /arf/home/$USER/isim_soyisim/gen_hizalama/input/sample_sra.csv
cp truba/input/sample_metadata.tsv \
  /arf/home/$USER/isim_soyisim/gen_hizalama/input/sample_metadata.tsv
```

Dosyadaki SRR accession'ları SRA Run Selector'dan alınmıştır. İkinci dosyada
aynı örneklerin SRX experiment accession'ları da referans olarak saklanır.
Seçim tablosu şöyledir:

| SRR kodu | Grup | GEO örnek adı | Dahil edilme gerekçesi |
|---|---|---|---|
| SRR7544606–SRR7544608 | control | GSM3294416–GSM3294418 | biyolojik tekrar |
| SRR7544609–SRR7544611 | knockdown | GSM3294419–GSM3294421 | biyolojik tekrar |

Bu dosya yalnızca erişim kodlarını içerir; grup bilgisi daha sonra
`samplesheet.csv` ve öğrencinin ayrı metadata tablosundan doğrulanmalıdır.

### 4. Pipeline'ları sırayla gönderin

Bu iki işlem bağımsız değildir. `rnaseq`, `fetchngs` tarafından üretilen
`samplesheet.csv` dosyasını kullanır. Bu nedenle ilk iş tamamlanmadan ikinci işi
başlatmayın.

#### 4a. SRA/GEO indirme: `nf-core/fetchngs`

```bash
cd /arf/scratch/$USER
mkdir -p /arf/scratch/$USER/logs
sbatch /arf/home/$USER/isim_soyisim/gen_hizalama/1_nf_fetch.slurm
squeue -u "$USER"
```

Slurm, betiği başlatmadan önce log dosyasını açar. Bu nedenle `logs/`
klasörünü `sbatch` öncesinde oluşturun. Her iki işin logları
`/arf/scratch/$USER/logs/` altında bulunur.

İş numarasını not edin. İş bittikten sonra başarılı olduğunu ve samplesheet'in
oluştuğunu kontrol edin:

```bash
ls -lh fetchngs_GSE117415/samplesheet/samplesheet.csv
head -n 5 fetchngs_GSE117415/samplesheet/samplesheet.csv
```

İş başarısız olursa log dosyasını bulun ve aynı Nextflow work directory ile
`-resume` kullanın. İşi teşhis etmeden yeni bir çıktı klasörü oluşturmayın.

#### 4b. Hizalama ve sayım: `nf-core/rnaseq`

`fetchngs` başarılı olduktan sonra:

```bash
cd /arf/scratch/$USER
mkdir -p /arf/scratch/$USER/logs
sbatch /arf/home/$USER/isim_soyisim/gen_hizalama/2_nf_rnaseq.slurm
squeue -u "$USER"
```

Bu script `hg38`, HISAT2 ve gene-level featureCounts kullanır. Çıktılar
`rnaseq_GSE117415/` altında, geçici process dosyaları ise
`/arf/scratch/$USER/nf_work_rnaseq_GSE117415` altında tutulur.

### 5. Alternatif: bağımlı Slurm gönderimi

Dosya yolları ve örnek tablosu önceden doğrulanmışsa ikinci işi Slurm bağımlılığı
ile otomatik olarak kuyruğa koyabilirsiniz:

```bash
cd /arf/scratch/$USER
mkdir -p /arf/scratch/$USER/logs
FETCH_ID=$(sbatch --parsable /arf/home/$USER/isim_soyisim/gen_hizalama/1_nf_fetch.slurm)
echo "fetchngs job: $FETCH_ID"
sbatch --dependency=afterok:"$FETCH_ID" \
  /arf/home/$USER/isim_soyisim/gen_hizalama/2_nf_rnaseq.slurm
```

Bu komut `rnaseq` işini yalnızca `fetchngs` başarıyla biterse başlatır. Ancak
öğretim sırasında ilk çalıştırmada işleri ayrı ayrı göndermek ve samplesheet'i
elle incelemek daha güvenlidir.

### 6. Dört saatlik debug sınırı ve `-resume`

Slurm header'ındaki `-t 04:00:00` debug düğümünün zaman sınırıdır. Pipeline bu
süre içinde bitmezse iş durabilir; bu durumda:

1. log dosyasında son tamamlanan process'i belirleyin;
2. aynı `workDir` ve aynı config dosyasını koruyun;
3. script'i yeniden gönderin; Nextflow `-resume` ile tamamlanan process'leri
   tekrar çalıştırmaz;
4. çıktı klasörünü değiştirmeyin.

`fetchngs` ve `rnaseq` için kullanılan work directory'leri temizlemeyin; bunlar
yeniden başlatma bilgisini taşır.

## Önerilen uygulama verisi

### GSE117415 — SUNE-1 nazofarenks karsinomu hücre hattı

- Organizma: *Homo sapiens*
- Tasarım: DANCR siRNA knockdown ve siRNA kontrolü
- Öğretim tasarımı: üç knockdown ve üç kontrol biyolojik tekrar (`3 vs 3`)
- Amaç: Hem gerçek bir kanser biyolojisi sorusu hem de dört saatlik debug
  oturumunda yönetilebilir bir örnek sunmak

Bu çalışma, depoda bulunan şu takip materyalleriyle uyumludur:

- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/5_DESeq2_GSE117415.Rmd`
- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/1_nf_fetch.slurm`
- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/2_nf_rnaseq.slurm`

Öğrenciler doğrudan ezberlenmiş veya kaynağı belirsiz SRR listesi kullanmamalıdır.
Önce GEO/SRA metadatasını incelemeli, deney tasarımına uyan üç kontrol ve üç
knockdown SRR kodunu seçmeli, ardından `nf-core/fetchngs` ile bu altı örneği
indirmelidir. Üretilen `samplesheet.csv` dosyası son kez kontrol edilmelidir. Örnek
isimleri, grup etiketleri ve eşleşmeler ders günü yeniden doğrulanmalıdır.

## Öğrenme çıktıları

Ders sonunda öğrenci:

- TRUBA'da Slurm ile etkileşimli ve batch iş çalıştırabilir.
- Dört saatlik debug düğümü sınırını dikkate alarak küçük, yeniden başlatılabilir
  bir analiz planlayabilir.
- `nf-core/fetchngs` ile çalışma metadatası, SRA erişim kodları ve RNA-seq giriş
  dosyaları üretebilir.
- `nf-core/rnaseq` ile FASTQ → QC → hizalama → featureCounts akışını
  çalıştırabilir.
- Ham featureCounts tablolarını, örnek metadatası ile birlikte DESeq2'ye
  aktarabilir.
- PCA, örnek korelasyonu, MA/volkan grafiği ve FDR kullanarak sonuçları
  değerlendirebilir.
- Aday genleri GEPIA'da TCGA sağkalımı ile karşılaştırabilir.
- Cox orantılı riskler modelini yerel olarak kurup hazard ratio, güven aralığı ve
  p değerini doğru yorumlayabilir.
- Sonuçları kanıt, sınırlılık ve yeniden üretilebilirlik açısından sunabilir.

## Ders akışı

### 1. Tasarım ve veri kontrolü

Önce şu tabloyu doldurun. Bu tablo analiz başlamadan önce tamamlanmalıdır.

| Alan | Değer |
|---|---|
| Çalışma | GSE117415 |
| Organizma | İnsan |
| Karşılaştırma | DANCR knockdown vs kontrol |
| Biyolojik tekrar | 3 + 3 |
| Birincil kontrast | `knockdown - control` |
| Referans genom | `hg38` |
| Hizalayıcı | `hisat2` |
| Sayım | featureCounts, gene-level |

Kontrol listesi:

- Her örneğin biyolojik tekrar mı, teknik tekrar mı olduğunu kontrol edin.
- Kontrol ve knockdown örneklerinin etiketlerini `sample_title` alanından doğrulayın.
- FASTQ'ların paired-end veya single-end olduğunu kontrol edin.
- Grup etiketi ile örnek dosyası adını elle eşleştirin; yalnızca dosya sırasına
  güvenmeyin.

### 2. TRUBA oturumu ve dosya sistemi

PDF'deki komutlara uygun olarak önce `/arf/scratch` alanına geçin. Öğrenciler
login düğümünde ağır indirme, dönüştürme veya hizalama çalıştırmamalıdır.

```bash
cd /arf/scratch
sinfo
srun -p debug -N 1 -n 1 -c 4 -A EGITIM_HESABI \
  --time=00:30:00 --pty /usr/bin/bash -i
```

`EGITIM_HESABI` kendi hesap adıyla değiştirilmelidir. Etkileşimli oturum yalnızca
kurulum, dosya kontrolü ve kısa denemeler içindir. Asıl işler `.slurm` dosyasıyla
`sbatch` üzerinden gönderilir.

Temel izleme komutları:

```bash
squeue -u "$USER"
scontrol show job JOB_ID
scancel JOB_ID
```

### 3. `nf-core/fetchngs`: metadatanın ve giriş dosyasının hazırlanması

`fetchngs`, erişim kodlarından FASTQ'lara ek olarak örnek metadatası ve sonraki
nf-core iş akışı için örnek tablosu oluşturur. Örneğin ilk giriş dosyası bir
çalışma erişimi veya seçilmiş SRA erişim kodlarından oluşabilir:

```text
GSE117415
```

Eğer çalışma erişimi beklenenden fazla örnek döndürürse, `samplesheet.csv`
oluştuktan sonra yalnızca tasarıma uyan altı örneği seçin. Seçim kararını bir
`sample_metadata.tsv` dosyasında saklayın; bu dosya analiz raporunun parçasıdır.

Örnek batch betiği:

Nextflow 26.04 ve sonrasında varsayılan ayrıştırıcı, eski pipeline
yapılandırmalarındaki `check_max` gibi Groovy işlevlerini kabul etmez.
Bu derste `fetchngs` sürümünü `1.12.0` olarak sabitliyoruz ve iki betikte de
`NXF_SYNTAX_PARSER=v1` ile eski ayrıştırıcıyı seçiyoruz.
[Nextflow 26.04 geçiş rehberi](https://docs.seqera.io/nextflow/migrations/26-04)

```bash
#!/bin/bash
#SBATCH -p debug
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 24
#SBATCH --mem=48G
#SBATCH -A EGITIM_HESABI
#SBATCH -J nf_fetch_GSE117415
#SBATCH -o /arf/scratch/%u/logs/%x_%j.log
#SBATCH -t 04:00:00

set -euo pipefail

module load lib/java/jdk-17
export PATH="$HOME/bin:$PATH"
export NXF_SYNTAX_PARSER=v1
export NXF_HOME="/arf/scratch/$USER/.nextflow"
export NXF_WORK="/arf/scratch/$USER/nf_work_fetch_${SLURM_JOB_ID}"
export NXF_APPTAINER_CACHEDIR="/arf/scratch/$USER/apptainer_cache"
export APPTAINER_CACHEDIR="$NXF_APPTAINER_CACHEDIR"
export TMPDIR="/arf/scratch/$USER/tmp_fetch_${SLURM_JOB_ID}"
mkdir -p "$NXF_HOME" "$NXF_WORK" "$NXF_APPTAINER_CACHEDIR" "$TMPDIR"

nextflow run nf-core/fetchngs \
  -r 1.12.0 \
  --input /arf/home/$USER/isim_soyisim/gen_hizalama/input/GSE117415.csv \
  --outdir /arf/home/$USER/isim_soyisim/gen_hizalama/fetchngs_GSE117415 \
  --nf_core_pipeline rnaseq \
  --download_method sratools \
  -profile apptainer \
  -c /arf/home/$USER/HPC-Tutorials/Truba/nf_rnaseq/run_fetch.config \
  -resume
```

Göndermeden önce `EGITIM_HESABI`, e-posta, yollar ve giriş dosyası
değiştirilmelidir. Debug düğümünün dört saat sınırı nedeniyle bu adımı ve
RNA-seq adımını aynı anda başlatmayın; önce fetch işinin logunu ve çıktılarını
kontrol edin.

### 4. `nf-core/rnaseq`: hizalama ve gen sayımları

Fetchngs çıktısındaki örnek tablosunu inceleyin:

```bash
head -n 5 /arf/home/$USER/isim_soyisim/gen_hizalama/fetchngs_GSE117415/samplesheet/samplesheet.csv
```

Sonra RNA-seq işini çalıştırın. Mevcut TRUBA şablonu `local` executor kullanır;
bu, zaten ayrılmış debug düğümü içinde görevleri çalıştırır ve iç içe Slurm işi
göndermeyi önler.

```bash
export NXF_SYNTAX_PARSER=v1
nextflow run nf-core/rnaseq \
  -r 3816d48abd \
  --input /arf/home/$USER/isim_soyisim/gen_hizalama/fetchngs_GSE117415/samplesheet/samplesheet.csv \
  --outdir /arf/home/$USER/isim_soyisim/gen_hizalama/rnaseq_GSE117415 \
  --genome hg38 \
  --aligner hisat2 \
  --featurecounts \
  --featurecounts_group_type gene_id \
  -profile apptainer \
  -c /arf/home/$USER/HPC-Tutorials/Truba/nf_rnaseq/run_rnaseq.config \
  -work-dir /arf/scratch/$USER/nf_work_rnaseq_GSE117415 \
  -resume
```

İş zaman sınırına takılırsa `-resume` ile devam edin; çalışma dizinini ve çıktı
yolunu değiştirmeyin. Aşağıdaki dosyaları teslim öncesi kontrol edin:

- MultiQC raporu ve FastQC sonuçları
- hizalama özetleri
- featureCounts veya `ReadsPerGene.out.tab` dosyaları
- nf-core pipeline raporu ve log dosyası
- kullanılan config, Slurm betiği ve komut geçmişi

### Count dosyalarını nerede bulacağız?

RNA-seq işi tamamlandıktan sonra sonuç klasörüne gidin ve count dosyalarını
arama komutuyla bulun:

```bash
cd /arf/home/$USER/isim_soyisim/gen_hizalama/rnaseq_GSE117415

find . -type f \( \
  -iname "*featureCounts*" -o \
  -iname "*counts*" -o \
  -iname "*ReadsPerGene*" \
\) | sort
```

Gene-level featureCounts çıktıları çoğunlukla şu klasör altında bulunur:

```text
rnaseq_GSE117415/featurecounts/
```

Pipeline sürümüne ve seçilen hizalayıcıya göre dosya adları değişebilir. Bu
nedenle klasör adını varsaymak yerine yukarıdaki `find` komutuyla gerçek
çıktıları kontrol edin. nf-core/rnaseq genellikle her örnek için ayrı bir count
dosyası üretir; DESeq2'ye doğrudan verilecek tek bir nihai matris her zaman hazır
bulunmaz.

DESeq2'ye aktarmadan önce:

1. Her örneğin count sütununu tek bir matriste birleştirin.
2. `N_unmapped`, `N_multimapping`, `N_noFeature` ve `N_ambiguous` gibi özet
   satırlarını çıkarın.
3. Satırları gen kimlikleri, sütunları örnekler olacak şekilde düzenleyin.
4. Matris sütun adlarını `samplesheet.csv` içindeki örneklerle eşleştirin.
5. DESeq2'ye normalize edilmiş değerler değil, ham integer sayımlar verin.

### 5. RStudio ve DESeq2

Öğrenciler yalnızca normalleştirilmiş ifadeyi değil, DESeq2'ye ham integer
sayımları vermelidir. `N_unmapped`, `N_multimapping`, `N_noFeature` ve
`N_ambiguous` satırları gen matrisi içine alınmamalıdır.

Minimum iş akışı:

```r
library(DESeq2)

# counts: satırlar genler, sütunlar örnekler; ham integer sayımlar
# coldata: rownames(coldata) == colnames(counts)
# coldata$condition: control veya knockdown

dds <- DESeqDataSetFromMatrix(
  countData = round(as.matrix(counts)),
  colData = coldata,
  design = ~ condition
)

keep <- rowSums(counts(dds) >= 10) >= 3
dds <- dds[keep, ]
dds <- DESeq(dds)

res <- results(dds, contrast = c("condition", "knockdown", "control"))
res <- res[order(res$padj), ]
```

Raporlanacak minimum görseller:

- örnek korelasyon ısı haritası
- VST/rlog sonrası PCA
- MA grafiği
- etiketlenmiş volkan grafiği
- en anlamlı adayların count plot'ları

`padj < 0.05` ve biyolojik olarak anlamlı bir `|log2FoldChange|` eşiği birlikte
kullanılmalıdır. Sadece en küçük p değerine sahip genleri seçmek yeterli değildir.

### 6. GEPIA ile TCGA sağkalım kontrolü

DESeq2 sonucundan aday genleri seçin ve her aday için şu bilgileri kaydedin:

| Gen | log2FC | padj | Yön | Hücresel hipotez |
|---|---:|---:|---|---|
| … | … | … | up/down | … |

GEPIA'da gen sembolünü kullanarak ilgili kanser türündeki TCGA kohortunu seçin.
Genin yüksek ve düşük ifade gruplarının overall survival eğrilerini, örnek
sayısını, kesim yöntemini ve p değerini not edin. Birden fazla gen test ediliyorsa
çoklu test sorununu ve veri tabanının varsayılan kesim yöntemini açıklayın.

GEPIA sonucu, öğrencinin RNA-seq deneyinde bulduğu değişimin hastalarda aynı
şekilde gözleneceğini kanıtlamaz. Hücre hattı modeli, TCGA tümör heterojenitesi
ve klinik kovaryatlar birbirinden farklıdır.

### 7. Yerel Cox orantılı riskler modeli

GEPIA'daki grafik bir son kontrol olarak kullanılabilir; öğrenciler aynı soruyu
yerel olarak da modellemelidir. Bunun için TCGA'dan indirilen ve en azından
`time`, `status` ve aday gen ifade sütunlarını içeren bir tablo kullanın.

```r
library(survival)

tcga <- read.csv("tcga_survival_expression.csv")

# status: 1 = olay/death, 0 = censored
fit <- coxph(
  Surv(time, status) ~ gene_expression,
  data = tcga
)

summary(fit)
exp(coef(fit))                 # hazard ratio
exp(confint(fit))              # %95 güven aralığı
cox.zph(fit)                   # proportional hazards kontrolü
```

Kovaryatların mevcut olması halinde yaş, cinsiyet ve evre gibi değişkenler de
modelde açıkça belirtilmelidir:

```r
fit_adjusted <- coxph(
  Surv(time, status) ~ gene_expression + age + stage,
  data = tcga
)
```

Yorumlama:

- `HR > 1`: ifade arttıkça olay riski artma yönünde ilişki.
- `HR < 1`: ifade arttıkça olay riski azalma yönünde ilişki.
- Güven aralığı 1'i içeriyorsa etki belirsiz olabilir.
- p değeri tek başına biyolojik veya klinik önem göstermez.
- Proportional-hazards varsayımı kontrol edilmeden Cox katsayısı kesin
  yorumlanmamalıdır.

## Dört saatlik debug düğümü için strateji

- İlk denemede altı örnekle sınırlı kalın; tüm projeyi indirmeyin.
- Container cache, Nextflow home ve work directory'yi scratch üzerinde tutun.
- Çıktıları kalıcı `/arf/home/$USER` alanına yazın.
- Her büyük adımı ayrı Slurm işi olarak gönderin.
- `-resume` için `work-dir` yolunu değiştirmeyin.
- Log dosyasında hata oluşmadan önceki son process'i belirleyin.
- İşi tekrar başlatmadan önce disk alanını, bellek kullanımını ve örnek sayısını
  kontrol edin.

Örnek zincir:

```bash
cd /arf/scratch/$USER
mkdir -p /arf/scratch/$USER/logs
FETCH_ID=$(sbatch --parsable \
  /arf/home/$USER/isim_soyisim/gen_hizalama/1_nf_fetch.slurm)
sbatch --dependency=afterok:"$FETCH_ID" \
  /arf/home/$USER/isim_soyisim/gen_hizalama/2_nf_rnaseq.slurm
```

Bu zinciri kullanmadan önce ikinci betiğin, ilk işin gerçekten oluşturduğu
`samplesheet.csv` yolunu kullandığını doğrulayın.

## Öğrenci teslimi ve jüri sunumu

Her öğrenci veya grup şunları teslim eder:

1. Veri kaynağı, deney tasarımı ve örnek seçim tablosu.
2. `fetchngs` ve `rnaseq` Slurm betikleri ile config dosyaları.
3. QC raporu ve hizalama/sayım özetleri.
4. DESeq2 kodu, PCA, MA/volkan grafikleri ve DEG tablosu.
5. En fazla beş aday gen için GEPIA sağkalım özeti.
6. En az bir aday gen için yerel Cox modeli ve varsayım kontrolü.
7. Sonuçların sınırlılıkları ve yeniden üretilebilirlik notu.

Sunumda şu sorulara cevap verilmelidir:

- Gruplar gerçekten bağımsız biyolojik tekrarlar mı?
- Örnekler PCA'da beklenen şekilde ayrılıyor mu?
- En güçlü DEG'ler istatistiksel ve biyolojik olarak inandırıcı mı?
- GEPIA ve yerel Cox sonuçları aynı mı; değilse olası nedenler neler?
- Dört saatlik kaynak sınırı analizin hangi kararlarını etkiledi?

## Kaynak materyaller

- Bu ders için TRUBA dosyalarının kopyaları: [`truba/`](truba/)
  - [`1_nf_fetch.slurm`](truba/1_nf_fetch.slurm): SRA/GEO verisini indirme
  - [`2_nf_rnaseq.slurm`](truba/2_nf_rnaseq.slurm): RNA-seq hizalama ve sayım
  - [`run_fetch.config`](truba/run_fetch.config): fetchngs kaynak ayarları
  - [`run_rnaseq.config`](truba/run_rnaseq.config): rnaseq process kaynak ayarları

Bu kopyalarda `EGITIM_HESABI`, `isim_soyisim` ve `your.email@example.org`
yer tutucularını kendi TRUBA hesap bilgilerinizle değiştirin. Kişisel tutorial
klasöründeki yolları doğrudan kullanmayın.

- [TRUBA HPC Commands](/home/issamonoploly/Downloads/Truba%20HPC%20Commands.pdf)
- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/Readme.Rmd`
- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/run_fetch.config`
- `~/RProjects/HPC-Tutorials/Truba/nf_rnaseq/run_rnaseq.config`
- [nf-core/fetchngs](https://nf-co.re/fetchngs/)
- [nf-core/rnaseq](https://nf-co.re/rnaseq/)
- `03-Hafta/Ders-Materyalleri/DESeq2-ile-de-analizi.rmd`

