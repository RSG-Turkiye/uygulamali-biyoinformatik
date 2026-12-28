# Hafta 3 Ödevi — DESeq2 ile Diferansiyel Gen İfadesi Analizi

Bu ödevin amacı yalnızca çalışan bir çıktı üretmek değildir. R Markdown
dosyasını kişisel olarak baştan sona yürütün, kafanızın karışmasına izin
verin, sorularınızı araştırın, açıklamaları deneyin ve aynı adımı tekrar
çalıştırın. Sürecin sonunda standart bir DESeq2 iş akışının her bölümünü
ve kodun neden o sırayla yazıldığını anlayabilmeniz beklenir.

İlk olarak [Ders Materyalleri klasöründeki DESeq2 README'sini](../Ders-Materyalleri/README.md)
ve R Markdown dosyasını baştan sona okuyun. Her kod bloğunun ne yaptığını
anlamadan kendi deneyinize geçmeyin. Anlamadığınız yerleri R yardım sistemi,
ChatGPT, aşağıdaki YouTube videoları veya güvenilir Bioconductor belgeleriyle
araştırın. Daha sonra kodu kendi kovaryat seçiminizle yeniden çalıştırın ve
sonuçları yorumlayın. Amaç, hazır kodu kopyalamak değil, iş akışını bağımsız
olarak açıklayabilmektir.

Bu ödevde önceki haftalarda oluşturduğunuz aynı ödev deposunda çalışmaya
devam edeceksiniz. Yeni bir depo oluşturmayın. Amaç, derste birlikte
çalıştırdığımız DESeq2 iş akışını tek başınıza yeniden kurmak ve deneysel
tasarım değiştiğinde analiz kodunun hangi bölümlerinin değiştirilmesi
gerektiğini görmektir.

## Ödev dosyalarını deponuza ekleme

Önce kendi ödev deponuzun ana klasörüne gidin. Aşağıdaki dosyaları ders
deposundan kendi deponuzdaki `03-Hafta/Odevler/` klasörüne indirin veya
kopyalayın:

- [DESeq2 analiz R Markdown dosyası](../Ders-Materyalleri/DESeq2-ile-de-analizi.rmd)
- [GEO üst veri dosyası](../Ders-Materyalleri/data/GSE52778-GEO-full-metadata.csv)
- [Kurulum ve paket gereksinimleri](../Ders-Materyalleri/DESeq2-kurulum-gereksinimleri.md)
- [Güncel `.gitignore` dosyası](../../.gitignore)

Ödev klasörünün sonunda yaklaşık olarak aşağıdaki yapıya sahip olması
beklenir:

![Hafta 3 ödev klasörünün beklenen yapısı](images/hafta-3-odev-klasor-yapisi.png)

### GitHub'dan dosyaları indirme

GitHub'da `03-Hafta/Ders-Materyalleri/` klasörünü açın. R Markdown dosyasını
seçtiğinizde dosya sayfasındaki **Raw** düğmesine veya indirme simgesine
tıklayarak dosyayı bilgisayarınıza kaydedebilirsiniz. Aynı işlemi veri CSV'si
ve kurulum rehberi için tekrarlayın. Klasör görünümü ve ham dosya indirme
düğmesi aşağıdaki görsellerde gösterilmiştir.

![GitHub'da Ders Materyalleri klasörü](images/github-ders-materyalleri-klasoru.png)

![GitHub'da ham dosya indirme düğmesi](images/github-raw-dosya-indirme.png)

### Windows + WSL ile dosyalara ulaşma

Windows kullanıyorsanız önce PowerShell'de `wsl` komutuyla Ubuntu'yu başlatın.
VS Code'da `Ctrl + Shift + P` → **WSL: Connect to WSL** seçeneğini açın ve
WSL terminalinde çalıştığınızı doğrulayın. Depoyu daha önce klonladıysanız
ödev klasörüne şu şekilde gidin:

```bash
cd ~/uygulamali-biyoinformatik-odevleri/03-Hafta/Odevler
pwd
ls
```

VS Code'u bu klasörde açmak için `code .` komutunu kullanabilirsiniz. Windows
Dosya Gezgini'nden aynı WSL dosyalarına ulaşmak için adres çubuğuna aşağıdaki
yolu yazın ve `<kullanici-adiniz>` ile dağıtım adını kendi bilgisayarınıza göre
değiştirin:

```text
\\wsl$\Ubuntu\home\<kullanici-adiniz>\uygulamali-biyoinformatik-odevleri\03-Hafta\Odevler
```

WSL dağıtımınız farklı adlandırılmışsa (`Ubuntu-24.04` gibi) `Ubuntu` yerine
`wsl -l -v` çıktısında görünen adı kullanın. Dosyaları Windows tarafında
indirdiyseniz, WSL terminalinde `cp` veya VS Code Explorer ile bu klasöre
kopyalayın.

`.gitignore` dosyasını deponuzun ana klasörüne koyun veya mevcut dosyanızı
güncel sürümle birleştirin. Bu sürüm, RStudio/Positron çalışma dosyaları,
önizleme klasörleri ve diğer geçici dosyaların Git'e eklenmesini engeller.
Kişisel ödev deponuzda daha önce izlenen dosyaları silmeniz gerekmez; yalnızca
bundan sonra oluşturulan gereksiz dosyaların izlenmediğini kontrol edin.

R Markdown dosyasını çalıştırırken çalışma dizininiz, dosyanın bulunduğu
`03-Hafta/Odevler/` klasörü olmalıdır. Analizi yalnızca **Knit** ederek
bitirmek yerine her kod bloğunu sırayla elle çalıştırın. Bir blok hata
verirse hatanın nedenini araştırın, düzeltmeyi not edin ve sonraki bloğa
geçmeden önce nesnelerin doğru oluştuğunu kontrol edin.

## Ana görev

Derste kullanılan iş akışını çalıştırın ve modeldeki kovaryatları değiştirin.
Kovaryatları [GSE52778 GEO üst veri dosyasındaki](../Ders-Materyalleri/data/GSE52778-GEO-full-metadata.csv)
anlamlı bir veya birkaç değişkenden seçin. Örneğin hücre hattı, tedavi,
donör veya deneysel koşul gibi bir değişkeni inceleyebilirsiniz. Seçtiğiniz
değişkenin gerçekten üst veride bulunduğunu, faktör düzeylerini ve her
düzeydeki örnek sayısını analizden önce gösterin.

### Kovaryat değiştirme örnekleri

Aşağıdaki örnekler, aynı veri setiyle farklı biyolojik sorular kurmak için
tasarım formülünü nasıl değiştirebileceğinizi gösterir. Her örneği doğrudan
çalıştırmadan önce sayım matrisinizde ilgili örneklerin bulunduğunu ve örnek
üst verisiyle sütun adlarının eşleştiğini kontrol edin. Sağlanan sekiz örnekli
sayım matrisi yalnızca `Untreated` ve `Dexamethasone` örneklerini içerir;
`Albuterol` karşılaştırması için ilgili sayımları da edinmeniz gerekir.

```r
# 1. Mevcut sekiz örnekte: deksametazon ve kontrol
dds <- DESeqDataSetFromMatrix(
  countData = counts_data,
  colData = sample_info,
  design = ~ cellLine + dexamethasone
)
res_dex_vs_control <- results(
  DESeq(dds),
  contrast = c("dexamethasone", "treated", "untreated")
)

# 2. GEO üst verisindeki tedavi düzeyleriyle: Dexamethasone ve Albuterol
table(geo_metadata[["treatment:ch1"]])
geo_metadata$treatment <- factor(
  geo_metadata[["treatment:ch1"]],
  levels = c("Untreated", "Dexamethasone", "Albuterol",
             "Albuterol_Dexamethasone")
)

# İlgili sayım matrisi ve örnekler hazır olduğunda:
dds_treatment <- DESeqDataSetFromMatrix(
  countData = treatment_counts,
  colData = geo_metadata,
  design = ~ `cell line:ch1` + treatment
)
dds_treatment <- DESeq(dds_treatment)
res_dex_vs_albuterol <- results(
  dds_treatment,
  contrast = c("treatment", "Dexamethasone", "Albuterol")
)

# 3. Kombine tedavi ve kontrol
res_combination_vs_control <- results(
  dds_treatment,
  contrast = c("treatment", "Albuterol_Dexamethasone", "Untreated")
)
```

Bu örneklerdeki `treatment_counts` yer tutucu bir addır; elinizde bu
örnekleri içeren eşleşmiş ham sayım matrisi yoksa bu modeli çalıştırmayın.
Ödevde hangi soruyu seçtiğinizi, hangi örneklerin kullanılabildiğini ve
`contrast` içindeki iki düzeyin neden seçildiğini açıklayın.

Modeli değiştirirken şu noktaları açıklayın:

1. `colData` içinde hangi sütunları kullandınız?
2. Tasarım formülünüz (`design`) nedir ve her terim neyi temsil ediyor?
3. Referans düzeyi hangisi ve log2 kat değişimi hangi yöne göre yorumlanıyor?
4. Hangi örnekleri ve neden dışarıda bıraktınız? Dışlama kararı varsa bunu
   PCA, korelasyon veya deney bilgisiyle gerekçelendirin.

Kodun geri kalanını mümkün olduğunca koruyun. QC, normalizasyon, DESeq2
modeli, MA grafiği, yayılım grafiği, volkan grafiği, ısı haritası ve GSEA
adımlarının her birini çalıştırın. Sonuçlarınız dersteki sonuçlarla aynı
olmak zorunda değildir; değişen kovaryat ve referans düzeyi nedeniyle
farklı sonuç beklenebilir.

## Sunum teslimi

Sonuçlarınızı kısa bir sunumda anlatın. [Örnek DE analiz sunumunu](Örnek%20DE%20Analiz%20Sunumu.pdf)
biçim ve ayrıntı düzeyi için örnek olarak kullanın. Bu PDF, teslimde
kullanılacak tek doğru içerik değildir; kendi deney tasarımınızı ve kendi
sonuçlarınızı açıkça açıklayın.

Sunumda en az şu bölümler bulunsun:

- deney sorusu ve seçtiğiniz kovaryatlar
- veri setinin ve örneklerin kısa tanımı
- analiz tasarımı ve referans düzeyi
- PCA ve örnek korelasyonu ile kalite kontrolü
- ham/normalize sayımların ve MA/yayılım grafiklerinin yorumu
- Ensembl kimlikli ve gen sembollü volkan grafikleri
- seçtiğiniz genlerin ısı haritası
- GSEA sonuçları ve en az bir biyolojik yorum
- sınırlılıklar, beklenmedik sonuçlar ve sonraki adım önerileri

Her görselin altında ne gördüğünüzü ve bunun analiz kararınızı nasıl
etkilediğini bir veya iki cümleyle yazın. Sadece grafiği eklemek yeterli
değildir.

## Arka plan okuması

### Veri seti ve araştırma makalesi

Analizden önce [GEO: GSE52778](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52778)
sayfasındaki özet, deney tasarımı, örnek açıklamaları ve işlem bilgilerini
okuyun. Ardından veri setini tanımlayan [Himes ve arkadaşlarının araştırma
makalesini](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0068406)
inceleyin. Sunumunuzda şu sorulara yanıt verin:

- Kaç hücre hattı, koşul ve biyolojik tekrar vardır?
- Deksametazon uygulaması neyi test etmektedir?
- GEO'daki örnek kimlikleri ile analiz matrisindeki sütunlar nasıl
  eşleşmektedir?
- Bu deneysel tasarım, hangi biyolojik çıkarımları destekler ve hangilerini
  desteklemez?

### Fonksiyonları kendiniz araştırın

Anlamadığınız her R fonksiyonu için R konsolunda yardım sayfasını açın:

```r
?DESeq
?results
?plotMA
?pheatmap
?gseGO
```

Fonksiyonun yardım sayfasından en az beş fonksiyon seçin ve sunum notlarınızda
her birinin girdisini, temel çıktısını ve analizdeki rolünü bir cümleyle
özetleyin. Yardım sayfasını okumak, yalnızca kodu kopyalamaktan daha iyi bir
analiz alışkanlığı geliştirir.

RStudio'da yardım sayfasını açmak için konsola `?fonksiyon_adı` yazın. Örneğin:

```r
?DESeqDataSetFromMatrix
```

Yardım sayfasında **Description**, **Usage**, **Arguments**, **Value** ve
**Examples** bölümlerini inceleyin. `Usage` bölümünde fonksiyonun alabileceği
parametreleri ve varsayılan değerleri, `Arguments` bölümünde ise her
parametrenin anlamını bulabilirsiniz. Fonksiyon adını bilmiyorsanız RStudio
Help panelindeki arama kutusunu kullanın. Aşağıdaki görseller, konsoldan
yardım çağırma ve açılan DESeq2 yardım sayfasında parametreleri bulma
akışını gösterir.

![R konsolunda yardım çağırma](images/r-help-command.png)

![DESeq2 yardım sayfasında Usage ve parametreler](images/deseq2-help-page.png)

Kodda gördüğünüz bir fonksiyonun parametrelerini değiştirmeden önce yardım
sayfasındaki varsayılan değeri ve örnek kullanımları okuyun. Örneğin
`DESeqDataSetFromMatrix()` için `countData`, `colData` ve `design`
parametrelerinin veri tiplerini kontrol edin.

![DESeqDataSetFromMatrix() çağrısının kod içinde kullanımı](images/deseq2-constructor-code.png)

### Tidyverse ve veri çerçevesi temelleri

R Markdown dosyasında `tidyverse` araçlarıyla veri çerçevelerini sık sık
seçiyor, süzüyor ve yeni sütunlar oluşturuyoruz. [Tidyverse başlangıç
rehberini](https://www.tidyverse.org/learn/) ve [dplyr referansını](https://dplyr.tidyverse.org/reference/)
okuyun. Aşağıdaki yapıların her birini kendi veri dosyanız üzerinde deneyin
ve ne yaptığını birer cümleyle açıklayın:

```r
# Pipe: soldaki nesneyi sağdaki fonksiyona aktarır.
sample_info |> dplyr::count(dexamethasone)

# $: bir veri çerçevesinden veya listeden adlandırılmış bir sütun/öge seçer.
sample_info$cellLine

# select(): yalnızca istediğiniz sütunları tutar.
sample_info |> dplyr::select(sample, cellLine, dexamethasone)

# filter(): koşulu sağlayan satırları tutar.
sample_info |> dplyr::filter(dexamethasone == "treated")
```

RStudio'da sık kullanılan kısayolları da öğrenin:

- `Alt` + `-` (`Option` + `-`): `<-` atama operatörünü yazar.
- `Ctrl` + `Shift` + `M` (`Cmd` + `Shift` + `M`): pipe operatörünü ekler.
  RStudio sürümünüze göre bu kısayol `|>` veya ayarlarda seçili olan eski
  `%>%` biçimini ekleyebilir.

`<-`, hesaplanan değeri bir isme atamak için kullanılır; örneğin
`dds <- DESeq(dds)`. `=` de bazı durumlarda atama yapabilir, ancak özellikle
fonksiyon çağrılarında parametre adı vermek için kullanılır; örneğin
`results(dds, alpha = 0.05)`. Pipe (`|>`), soldaki nesneyi sağdaki fonksiyonun
ilk girdisi olarak aktarır ve uzun iç içe fonksiyon çağrılarını okunabilir
adımlara böler.

Özellikle şu soruları yanıtlayın: `|>` ile eski `%>%` pipe gösterimi
arasındaki temel fark nedir, `$` ile `select()` hangi durumda farklı
davranır, `filter()` içinde birden fazla koşul nasıl birleştirilir ve
`select()` ile `filter()` sırasını değiştirince sonuç neden değişebilir?

### DESeq2 nesnesini ve veri yapısını inceleme

`DESeqDataSet` nesnesi, gen sayımlarını, örnek üst verisini ve analiz
tasarımını tek bir Bioconductor nesnesinde bir arada tutar. RStudio'nun
**Environment** panelinde `dds` nesnesini bulun ve solundaki oka tıklayarak
nesneyi genişletin. Ardından aşağıdaki komutları çalıştırın:

```r
class(dds)
slotNames(dds)
dim(dds)
assayNames(dds)
head(assay(dds))
head(rowData(dds))
colData(dds)
metadata(dds)
design(dds)
```

`assay(dds)` gen × örnek sayım matrisini, `rowData(dds)` genlere ait bilgileri,
`colData(dds)` örneklerin koşul ve hücre hattı gibi üst verisini, `metadata(dds)`
ise nesneye eklenmiş genel bilgileri gösterir. `design(dds)` modelde hangi
kovaryatların kullanıldığını doğrular. Her bir çıktının satır ve sütun
anlamını kendi veri setiniz için yazın; yalnızca `class(dds)` sonucunu
kopyalamayın.

`SummarizedExperiment` ailesindeki nesnelerde genler satırlarda, örnekler
sütunlardadır. Aşağıdaki görselleri RStudio'da nesneyi genişletirken ve
`rowData()`, `assay()` ile `colData()` sonuçlarını incelerken karşılaştırma
referansı olarak kullanın. Görsellerdeki `geo` nesnesi örnek bir
`ExpressionSet` nesnesidir; sizin analizinizde ana nesne `dds` olacaktır.

![RStudio Environment panelinde nesne](images/r-object-environment.png)

![Nesne bileşenleri açılmış örnek ExpressionSet](images/deseq2-object-environment.png)

![SummarizedExperiment yapısı: genler, sayımlar, örnek üst verisi ve analiz bilgisi](images/summarized-experiment-structure.png)

Sunumunuzda `dds` nesnesinin sınıfını, boyutunu, tasarım formülünü ve
`colData(dds)` içindeki temel sütunları bir slaytta gösterin. Bu nesne
yapısını anlamak, DESeq2'nin hangi veriyi hangi modelle analiz ettiğini takip
etmenizi sağlar.

### QC grafiklerini yorumlama ve karar verme

PCA, örnek korelasyon ısı haritası, ham/normalize sayım karşılaştırması, MA
grafiği ve yayılım grafiği yalnızca sunuma eklenecek görseller değildir;
analizin kalite kontrol adımlarıdır. Her grafiğin neyi ölçtüğünü, beklenen
sağlıklı görünümü ve hangi görünümün uyarı gerektireceğini okuyun. Örneğin
örneklerden biri PCA'da diğerlerinden belirgin biçimde ayrılıyorsa veya
korelasyon ısı haritasında beklenmedik biçimde düşük korelasyon gösteriyorsa
örnek kimliğini ve deney kayıtlarını kontrol edin.

Rmd'deki akışı takip ederek QC sonucuna göre bilinçli karar verin. Gerekirse
aykırı örnekleri analizden çıkarın, ancak çıkarma kararını yalnızca grafiğe
bakıp otomatik olarak vermeyin. Örnek kimliği, teknik kayıtlar, biyolojik
tekrarlar ve diğer QC ölçümleriyle gerekçelendirin. Örnek çıkarırsanız:

- hangi örneği/örnekleri çıkardığınızı ve nedenini yazın;
- çıkarma öncesi ve sonrası PCA veya korelasyon grafiğini karşılaştırın;
- yeni örnek kümesiyle DESeq2 modelini yeniden kurun;
- sonuçların örnek çıkarma kararına ne kadar duyarlı olduğunu tartışın.

MA grafiğinde noktaların sıfır çevresindeki dağılımını, yayılım grafiğinde
gen-bazlı tahminlerin eğriyi nasıl izlediğini ve düşük sayımlardaki saçılmayı
değerlendirin. Bu grafikler beklenmedik görünüyorsa eşikleri veya sonuçları
yorumlamadan önce DESeq2 kılavuzundaki tanı açıklamalarını okuyun.

## DESeq2'nin arka planındaki istatistik

Aşağıdaki videoları izleyerek negatif binom dağılımı, boyut faktörü
normalizasyonu, Wald testi, diferansiyel ifade ve GSEA gibi kavramları
tekrar edin:

- [Fisher's exact test ve ORA istatistiklerine giriş](https://youtu.be/H1cUs6pql9s)
- [RNA-seq diferansiyel ifade analizine giriş](https://youtu.be/Yi4d7JIlAsM)
- [GSEA'ya genel bakış](https://youtu.be/egO7Lt92gDY)
- [RNA-seq normalizasyon yöntemleri](https://youtu.be/S1PcT5rp8c4)
- [DESeq2 iş akışı ve DESeq2 grafiklerini yorumlama](https://youtu.be/0b24mpzM_5M)

Algoritmalar hakkında daha fazla bilgi edinmek isteyenler için özellikle
normalizasyon, çoklu test düzeltmesi ve GSEA videolarına dönün. İzlediğiniz
videolardan bir kavramı kendi veri setinizdeki bir grafikle ilişkilendirin.

## p değeri ve çoklu test düzeltmesi

Sınıfta p değerini, şüpheci sıfır hipotezi (`H0`) altında gözlenen sonuç kadar
veya daha uç bir sonucu görme olasılığı olarak sezgisel biçimde kullandık.
Teknik olarak p değeri, `H0`'ın doğru olma olasılığı değildir; veri `H0`
altında ne kadar beklenmedik görünür, onu ölçer.

RNA-seq analizinde binlerce geni aynı anda sınadığımız için `p < 0.05`
eşiğini her gen için ayrı ayrı kullanmak çok sayıda yanlış pozitif üretir.
Bu nedenle çoklu test düzeltmesi gerekir:

| Yöntem | Kontrol ettiği hata | Genel özellik |
|---|---|---|
| Bonferroni | Aile-wise hata oranı (FWER) | Daha katı, yanlış pozitifleri güçlü biçimde sınırlar |
| Benjamini–Hochberg | Yanlış keşif oranı (FDR) | Genom çapındaki keşiflerde daha fazla güç sağlar |

DESeq2'nin `results()` çıktısındaki `padj`, varsayılan olarak Benjamini–
Hochberg ile düzeltilmiş p değeridir. Sunumunuzda en az bir gen için `pvalue`
ile `padj` değerini birlikte gösterin ve neden aynı olmadıklarını açıklayın.
Çoklu test düzeltmesinin neden gerekli olduğunu kendi sözlerinizle bir
paragrafta anlatın.

## Teslim kontrol listesi

- [ ] Aynı ödev deposunda `03-Hafta/Odevler/` klasöründe çalıştım.
- [ ] Rmd, veri dosyası ve güncel `.gitignore` dosyasını ekledim.
- [ ] Rmd'deki kod bloklarını sırayla elle çalıştırdım.
- [ ] Kovaryat ve referans düzeyi seçimimi açıkladım.
- [ ] QC, DE, grafik ve GSEA adımlarını yorumladım.
- [ ] QC grafiklerini yorumladım ve aykırı örnek kararı gerekiyorsa gerekçelendirdim.
- [ ] GEO kaydını ve araştırma makalesini okudum.
- [ ] En az beş R fonksiyonunun yardım sayfasını inceledim.
- [ ] `<-`, `|>`, `$`, `select()` ve `filter()` kullanımlarını kendi verimde denedim.
- [ ] `dds` nesnesinin sınıfını, bileşenlerini, boyutunu ve tasarımını inceledim.
- [ ] İstatistiksel arka plan videolarından öğrendiklerimi kullandım.
- [ ] `pvalue`, `padj`, FWER ve FDR arasındaki farkı açıkladım.
- [ ] Sunum PDF'sini ve kullandığım kod/veri dosyalarını commit ettim.
