# Hafta 4 · Grup projesi

Önümüzdeki bir hafta boyunca, oluşturduğunuz **4–5 kişilik gruplarla** kendi
biyolojik hipotezinizi kurun. Atölyede kullanılmamış bir GEO hücre hattı veya
doku veri setinde hipotezinizi inceleyin ve ilgili bulguyu seçtiğiniz bağımsız
bir kohortta sınayın. Projenizi jüriye **12 dakikada** sunacaksınız. Ardından
**3 dakika soru-cevap** olacak. Bölümleri paylaşabilir veya tek bir sunucu
seçebilirsiniz. Soru-cevaba tüm grup hazırlıklı gelsin.

Konu kanserle sınırlı değil. Örneğin bir ilacın yara iyileşmesiyle ilişkili gen
ifadesini değiştirip değiştirmediğini ve bu yanıtın bir hasta kohortunda geç
iyileşmeyle ilişkisini araştırabilirsiniz. Sağkalım yerine tedavi sonrası nüks,
tedavi yanıtı veya iyileşmeye kadar geçen süre gibi başka sonlanımlar da
seçebilirsiniz. Hipotez literatürde daha önce sınanmış olabilir. Böyle bir
çalışmayı yeniden inceliyorsanız kendi katkınızı belirtin. Örneğin farklı bir
doku, bağımsız bir kohort veya gerekçeli bir alt grup analizi seçin. Sunacağınız
sonuç grafiklerini kendi analizinizden üretin.

Yardıma ihtiyaç duyarsanız Slack'teki atölye kanalından bir mentora ulaşabilirsiniz.
Sorunuzla birlikte GEO erişim numarasını, karşılaştırmak istediğiniz grupları ve
takıldığınız adımı paylaşmanız yeterli.

## Bir haftalık çalışma planı

1. **Araştırma fikrini bir soruya çevirin.** Hangi doku veya hücre hattı,
   hangi müdahale veya koşul, hangi karşılaştırma ve hangi biyolojik yanıt?
   İlk literatür taramasında konuyla ilgili birkaç makaleye bakın. Ardından
   ayrıntılı okumaya geçmeden önce sorunun eldeki verilerle sınanabilir
   olup olmadığını kontrol edin.
2. **Keşif veri setini ve doğrulama kohortunu bulun.** Yapay zekâyı aramaya
   başlamak için kullanabilirsiniz. Örneğin şu istemi deneyin:

   > X ilacı uygulandığında yara iyileşmesiyle ilişkili genlerin ifade
   > değişimini incelemek istiyorum. Tedavi ve kontrol grupları olan bir
   > GEO veri seti ve iyileşme süresi kaydedilmiş bağımsız bir kohort için
   > adaylar öner. Her adayın erişim numarasını, veri türünü, örnek gruplarını
   > ve veriye nereden ulaşabileceğimi belirt.

   Önerilen kayıtları GEO'da ve ilgili makalede kendiniz doğrulayın. Kanser
   seçerseniz uygun bir GEO keşif veri setini, TCGA'daki ilgili kanser
   kohortuyla eşleştirebilirsiniz. [NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/) ·
   [UCSC Xena](https://xenabrowser.net/datapages/)
3. **Önce veriyi açın ve inceleyin.** GEO'da `Overall design`, `Platforms`,
   `Samples` ve `Supplementary file` alanlarına bakın. İfade matrisini ve
   örnek tablosunu açın, kimlikleri eşleştirin ve grup başına bağımsız
   biyolojik örnek sayısını çıkarın. Kohortta aday genlerin yanı sıra
   sonlanımın, gerekli klinik değişkenlerin ve gerekiyorsa takip süresinin
   bulunduğunu doğrulayın.

   **Uyarı. Kohortu seçmeden önce analize hazır gen sayım veya ifade
   matrisini ve gerekli klinik tabloyu indirebildiğinizi doğrulayın.
   Yalnızca HPC'de işlenmesi gereken ham FASTQ dosyaları sunan bir kohortu
   bu bir haftalık proje için seçmeyin.**

   Kohorta yalnızca çevrimiçi bir araçtan erişilebiliyorsa, aracın
   planladığınız doğrulama karşılaştırmasını desteklediğini baştan deneyin.
4. **Literatürü derinleştirin ve hipotezinizi yazın.** Benzer çalışmaların
   bulgularını ve açık bıraktıkları soruyu belirleyin. Bir cümlede,
   araştırdığınız koşulda neyin değişmesini beklediğinizi ve kohortta bunu
   hangi ölçümle sınayacağınızı yazın. Örneğin bir çalışma rektum kanserinde
   aday biyobelirteçler raporlamışsa, bu adayların nüksle ilişkisinin
   kadınlarda ve erkeklerde benzer olup olmadığını sorabilirsiniz.
5. **Keşif analizini çalıştırın.** Kalite kontrolünü yapın, karşılaştırmayı
   modelleyin, diferansiyel ifade ve gerekirse yolak analiziyle adayları
   belirleyin. Aday gen, imza veya yolak seçme ölçütünüzü kaydedin.
   Atölyedeki altı örnek bir sınır değildi. Uygun tasarımda daha fazla
   bağımsız biyolojik örnek kullanabilirsiniz.
6. **Kohortta sınayın ve yorumlayın.** Keşif verisinden gelen aday listesini,
   skor tarifini, sonlanımı ve varsa eşik veya takip penceresini doğrulama
   sonucuna bakmadan belirleyin. Örneklerin keşif çalışmasıyla örtüşüp
   örtüşmediğini kontrol edin. Aday işaretin yönünü, büyüklüğünü ve
   belirsizliğini raporlayın. Hipotez desteklenmezse hangi sonucun neden
   belirsiz kaldığını açıklayın.

### Birden fazla GEO çalışmasını birlikte analiz edecekseniz

Bu ödevde birden fazla GEO çalışmasını ortak bir DE analizinde
karşılaştırmak için üç koşulu kontrol edin. Her çalışma **bulk RNA-seq**
olmalı, **aynı dizileme cihazı modeliyle** üretilmiş olmalı ve
**normalize edilmemiş tam sayı gen sayımları** sunmalı. FPKM veya TPM matrislerini bu ortak
sayım analizine katmayın. Tek bir GEO çalışmasıyla ilerliyorsanız,
elinizdeki veri türüne uygun yöntemi seçebilirsiniz. [Hafta 3 DESeq2](../../03-Hafta/Ders-Materyalleri/README.md) ·
[Hafta 4 limma ve kohort analizi](../Ders-Materyalleri/README.md)

Aynı cihazla çalışılmış olsa bile türü, örnek tipini, kütüphane hazırlığını,
gen kimliklerini, referans anotasyonunu ve sayım yöntemini karşılaştırın.
Koşulların çalışmalar arasında nasıl dağıldığını tabloya dökün. Çalışma
etkisini tasarımda hesaba katın. Örneğin tüm kontroller bir çalışmadan ve
tüm tedaviler diğerinden geliyorsa, çalışma etkisiyle tedavi etkisini bu
verilerden ayıramazsınız. Tasarımlar uyumsuzsa birini keşif, diğerini
bağımsız doğrulama için değerlendirin.

Aşağıdaki ekran görüntülerinde GEO seri sayfasını ve cihaz modelinin
nerede yazdığını görebilirsiniz. **Platforms** satırında
**GPL24676 · Illumina NovaSeq 6000** görünüyor. Karşılaştıracağınız her
GEO kaydında bu satırı kontrol edin. [GEO GSE149614 kaydı](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE149614)

![GEO seri kaydında GSE149614 erişim numarası, başlık ve organizma](assets/geo-seri.png)

![GEO Platforms satırında GPL24676 ve Illumina NovaSeq 6000 cihaz modeli](assets/geo-platform.png)

## Sunum akışı

**Sunumu sade ve etkili hazırlayın.** Yapay zekâyı sunumu planlamak,
sonuçları yorumlamaya yardımcı olmak ve kendi açıklamanızı gözden geçirmek
için kullanabilirsiniz. Slaytları ve anlatımı grubunuz hazırlamalı.
Yapay zekâya hazır sunum ürettirip teslim etmeyin.

[Örnek grup sunumu (PDF)](Hafta-4-Ornek-Grup-Sunumu.pdf)
Hafta 4'teki melanom analizini aşağıdaki yapıyla anlatıyor. Volcano grafiğinin
ardından ifade ısı haritası, IFN-γ ve kontrol örneklerindeki gen ifade
desenlerini gösteriyor. Teşekkür slaydından sonra PCA, MA ve tam forest
grafiği yedek slayt olarak geliyor.

1. **Arka plan.** Soru biyolojik veya klinik açıdan neden önemli? Önceki
   çalışma ne buldu ve sizin inceleyeceğiniz hangi soru açık kaldı?
2. **Hipotez.** Bir slaytta beklediğiniz yönü, karşılaştırmayı ve ölçülecek
   sonlanımı açıkça yazın.
3. **Yöntem.** Bir slaytta kaynakları, grup başına örnek sayılarını ve
   analiz akışını şemayla gösterin. Aşağıdaki akışı sorunuza uyarlayın.
4. **Bulgular.** Her slayta bulguyu anlatan kısa bir başlık koyun. Örneğin
   “Tedavi sonrası inflamasyonla ilişkili genlerin ifadesi arttı.”
   Önce grafikte nerede ne gördüğümüzü, ardından bunun hipotez için ne
   ifade ettiğini söyleyin. Genlerden yolaklara geçerken biyolojik ilişkiyi
   kurun. Kohort grafiğinde hangi etkinin ne büyüklükte ve ne kadar
   belirsiz olduğunu gösterin.
5. **Sonuç ve sonraki adım.** Bu çalışmadan ne öğrendik? Hangi
   sınırlılık sonucu etkileyebilir? Somut bir sonraki deney önerin.
   Örneğin bir 2209-A projesinde biyopsilerde adayı qPCR ile ölçüp
   tedavi direnciyle ilişkisini 1–2 yıllık takipte sınamayı önerebilirsiniz.
6. **Teşekkür ve yedek slaytlar.** “Dinlediğiniz için teşekkürler”
   slaydından sonra PCA, MA grafiği, örnek ve olay sayıları, model
   değişkenleri ve tam yolak tablosunu ekleyin. Jürinin sorabileceği
   soruları düşünün ve ilgili şekli hızlıca açabilecek şekilde hazırlanın.

```mermaid
flowchart LR
    A["GEO · tedavi ve kontrol"] --> B["DESeq2 · diferansiyel ifade"]
    B --> C["GSEA · yolaklar"]
    C --> D["Önceden tanımlı ölçütle aday genler"]
    D --> E["Bağımsız kohort · klinik sonlanım"]
    E --> F["Örnek: sağkalım eğrisi ve Cox forest grafiği"]
```

## Grafik seçimi ve yorumlama

- **Slaydı uzaktan okunabilir tutun.** Bir büyük grafik veya okunabilir
  iki panel çoğu slayt için yeterlidir. Eksen, birim, grup etiketi ve
  örnek sayısını görünür tutun. Belirli bir genin gruplar arasındaki
  dağılımını ve tek tek örnekleri göstermek için kutu grafiği ve
  noktalar iyi bir seçim olabilir. Birçok genin ortak ifade desenini
  göstermek için ısı haritası kullanabilirsiniz.
- **GSEA veya ORA'yı sorunuza göre seçin.** GSEA ile sıralanmış gen
  listesindeki yönlü kaymayı değerlendirebilirsiniz. ORA ile belirli
  bir eşiği geçen genlerin, test edilen genler arasındaki uygun arka
  plana kıyasla hangi yolaklarda fazla temsil edildiğini sorabilirsiniz.
- **Yolak grafiğini sadeleştirin.** Benzer genleri paylaşan yolakları
  kümelendirin veya aile başına temsilci seçin ve seçim kuralını yazın.
  Aşağıdaki örnekte aynı Hallmark GSEA çıktısından MYC V1 ve V2
  gösteriliyor. Özet panelde mutlak NES değeri daha büyük olan V1
  kalıyor. Pozitif ve negatif yönlü bulgular birlikte görülebiliyor.
  Hipotezle çelişen önemli bulguları da sunun ve tam yolak tablosunu
  yedekte saklayın. [Örneğin analiz kaynağı](../Ders-Materyalleri/DE-GSE152755-FPKM.Rmd)
- **Sağkalım penceresini gerekçelendirin.** İlk aylara yakınlaşmak erken
  ayrımı daha okunur kılabilir. Eksen yakınlaştırması log-rank testini
  değiştirmez. Takibi gerçekten kısaltacaksanız klinik gerekçeyi
  önceden yazın ve geç olayları nasıl ele aldığınızı belirtin. Birkaç
  pencere arasından en küçük p değerini seçmeyin. Sağkalım dışındaki
  sonlanımlarda da zaman aralığını ve olay tanımını açıkça söyleyin.
- **Forest grafiğini yorumlayın.** Sağkalım analizinde adayların HR
  tahminlerini ve güven aralıklarını yan yana göstererek takip
  edilecek genleri önceliklendirebilirsiniz. Bir genin tek başına güçlü
  görünmesi, çok genli imzaya ek bilgi kattığını göstermez. Daha küçük
  bir panel öneriyorsanız bunu ayrı bir doğrulama sorusu olarak yazın.
- **Kod hazır olabilir, yorum size ait.** Atölye kodunu uyarlayabilir ve
  yapay zekâdan yardım alabilirsiniz. Her şeklin hangi örneklerle, hangi
  karşılaştırmayla üretildiğini ve hangi biyolojik iddiayı desteklediğini
  açıklayabilmelisiniz.

![Aynı GSEA sonuçlarından iki panel. Üstte MYC V1 ve V2 birlikte, altta V1 temsilci olarak seçilmiş. Her iki panelde de pozitif ve negatif NES değerleri gösteriliyor.](assets/gsea-yolak-secimi.png)

## Puanlama

**100 temel puan ve en fazla 5 yaratıcılık bonusu.** Jüri, araştırma
sorusunun, verilerin ve grafiklerden çıkarılan biyolojik yorumun
birbirine ne kadar iyi bağlandığını değerlendirecek. Kod karmaşıklığı
puanlama ölçütü değildir.

| Ölçüt | Puan | Jüri neye bakacak? |
| --- | ---: | --- |
| Arka plan ve hipotez | 20 | Literatür bağlamı, açık bir soru ve sınanabilir beklenti |
| Veri seçimi ve yöntem | 20 | GEO tasarımı, doğru karşılaştırma, kalite kontrolü ve yöntemin veriye uygunluğu |
| Kohortta doğrulama | 20 | Bağımsız kohortun ve sonlanımın uygunluğu, doğrulamanın açıklığı |
| Biyolojik yorum ve sonuç | 25 | Grafiklerle tutarlı yorum, alternatif açıklamalar, belirsizlik ve somut sonraki adım |
| Görsel anlatım ve soru-cevap | 10 | Okunabilir grafikler, 12 dakikaya sığan akış ve yöntem kararlarını açıklayabilme |
| Grubun hazırladığı sade sunum | 5 | Kendi hazırladığınız slaytlar, her slaytta net bir ana mesaj ve bulguları kendi sözlerinizle açıklama |
| Yaratıcılık bonusu | +5'e kadar | Atölyenin kanser örneğinin dışına çıkan gerekçeli bir konu veya mevcut bir çalışmaya özgün bir bakış |

Hipotezin desteklenmemesi puan kaybı sebebi değildir. Jüriye hangi sonuca
hangi kanıtla vardığınızı gösterin.
