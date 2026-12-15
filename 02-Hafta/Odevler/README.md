# Hafta 2 Ödevleri — Python temelleri

Git ve GitHub ile çalışma akışı için [Git ve GitHub kullanım rehberine](Git-Kullanim-Rehberi.md) bakınız.

Bu klasördeki ödevler, öğrencilerin kendi ödev depolarında çalıştırması ve geliştirmesi için hazırlanmıştır. Python ve Jupyter uygulaması, ilk haftadaki kurulum çalışmasından sonra burada başlayacaktır.

## Dersten önce hazırlık

Zamanı olan katılımcıların, ikinci hafta buluşmasından önce [Python programlama notebook'unu](../Ders-Materyalleri/Ders-2-Python-Programlama.ipynb) baştan sona incelemesi önerilir. Notebook'u çalıştırmak zorunlu değildir; amaç konu başlıklarına ve örneklere önceden göz atmaktır. Anlaşılmayan yerleri ikinci hafta birlikte ele alacağız.

## Beklenen kişisel depo yapısı

Öğrencilerin kişisel ödev deposunda Hafta 2 için aşağıdaki dosya ve klasörlerin bulunması beklenir:

![Hafta 2 ödev deposu beklenen dosya yapısı](images/ders-01-odev-depo-yapisi.png)

```text
uygulamali-biyoinformatik-odevleri/
├── 02-Hafta/
│   ├── images/
│   ├── data/
│   │   ├── dna.txt
│   │   └── kodon_tablosu.tsv
│   ├── 2_mutasyon_tanimi.py
│   ├── README.md
│   ├── 3_rna_translasyon.py
│   ├── 1_ters_kompliment.py
│   └── 4_gc_orani.py
├── README.md
└── uygulamali-biyoinformatik-odevleri.code-workspace
```

## Dosya ve klasörlerin amacı

- `02-Hafta/`: Hafta 2 ödevlerine ait dosyalar.
- `02-Hafta/images/`: Ödev açıklamalarında kullanılacak görseller.
- `02-Hafta/data/`: Dosya okuma ödevi için indirilecek veri dosyaları.
- `2_mutasyon_tanimi.py`: Mutasyon tanımlama ödevi için Python betiği.
- `3_rna_translasyon.py`: RNA dizisini amino asit dizisine çevirme ödevi için Python betiği.
- `1_ters_kompliment.py`: DNA dizisinin ters komplementini bulma ödevi için Python betiği.
- `4_gc_orani.py`: DNA dizisinin GC oranını hesaplama ödevi için Python betiği.
- `02-Hafta/README.md`: Hafta 2 ödevlerinin açıklaması ve çalışma yönergeleri.
- Kök `README.md`: Kişisel ödev deposunun genel açıklaması.
- `uygulamali-biyoinformatik-odevleri.code-workspace`: Depoyu VS Code ile açmak için çalışma alanı dosyası.

### Dosya okuma için gerekli dosya

RNA translasyonu ödevinde kodon tablosu artık Python dosyasının içine kopyalanmamalıdır. Aşağıdaki dosyayı indirip kişisel ödev deponuzda `02-Hafta/data/kodon_tablosu.tsv` konumuna kaydedin:

- [kodon_tablosu.tsv dosyasını indir](data/kodon_tablosu.tsv)

Dosyanın her satırında bir kodon ve amino asit karşılığı gerçek bir tab karakteriyle ayrılmıştır. Dosya olmadan `3_rna_translasyon.py` içindeki `KODON_TABLOSU` sözlüğü oluşturulamaz.

GC oranı ödevi için örnek DNA girdisini de indirip kişisel ödev deponuzda `02-Hafta/data/dna.txt` konumuna kaydedin:

- [dna.txt dosyasını indir](data/dna.txt)

`4_gc_orani.py`, bu dosyayı `read()` ve `strip()` ile okuyup sınıfta gösterilen A/T/G/C sayaçları ve açık aritmetik işlemlerle GC yüzdesini hesaplar.

Dosyada başlık satırı bulunmaz. Sütunları açıklamak için aşağıda temsili başlık satırını gösteriyor, ardından dosyanın ilk beş gerçek kaydını veriyoruz:

```text
kodon	amino_asit
UUU	F
UUC	F
UUA	L
UUG	L
UCU	S
```

> Bu yapı, ödev deposunun başlangıç düzenini gösterir. Dosyaların içeriği ve ödev kuralları ilgili dersin README dosyasında açıklanır.

## Kontrol

Depo kökünde aşağıdaki komutla yapınızı kontrol edebilirsiniz:

```bash
tree -L 5
```

Çıktınız yukarıdaki yapıyla aynı olmalı; dosya adlarında Türkçe karakter veya boşluk kullanmayın.

## Kod dosyalarının temel yapısı

Ödev dosyalarınızda aşağıdaki Python yapısını kullanınız:

- **Shebang:** `#!/usr/bin/env python3` satırı, dosyanın Python 3 ile çalıştırılacağını belirtir.
- **Modül docstring'i:** Dosyanın en üstündeki üç tırnaklı açıklama, modülün amacını belirtir.
- **`main()`:** Kullanıcı girdisi alma ve ekrana yazdırma gibi çalıştırma işlemlerini bu fonksiyon içinde tutunuz.
- **`if __name__ == "__main__":`:** `main()` fonksiyonunu yalnızca dosya doğrudan çalıştırıldığında çağırır; dosya içe aktarıldığında bu işlemler kendiliğinden çalışmaz.
- **`return` ve `print()`:** Fonksiyonlar analiz sonucunu `return` ile çağıran koda vermelidir. `print()` yalnızca sonucu ekrana gösterir; bir değeri geri döndürmez.

### Bu ders için kodlama yaklaşımı

Bu ilk ödevlerde algoritmanın adımlarını açıkça görebilmek için temel Python yapılarını kullanınız. Özellikle karakterleri ve dizileri `for` veya `while` döngüleriyle tek tek işleyiniz. Sözlükler, koşullar, `range()`, `.upper()`, `len()`, `append()` ve temel string dilimleme kullanılabilir.

`str.maketrans()`, `.translate()`, liste üreteçleri, `zip()`, `enumerate()`, `map()`, `filter()` ve benzeri daha özelleşmiş veya kısa yazım sağlayan araçları bu ödevlerde kullanmayınız. Bu yaklaşım daha uzun kod üretebilir; amaç, algoritmanın her adımını görünür kılmaktır. Daha kısa ve özelleşmiş çözümler ilerleyen derslerde ele alınacaktır.

## Ödev 1 — DNA dizisinin ters komplementi

**Derste birlikte çözülecek örnek.**

DNA'nın iki zinciri antiparaleldir. A ile T, G ile C eşleşir. Bir dizinin ters komplementi, tamamlayıcı dizinin 5′ → 3′ yönünde yazılmasıyla elde edilir.

![DNA ters komplementi](images/ters-komplement.svg)

`1_ters_kompliment.py` dosyasında `ters_kompliment(dizi)` fonksiyonunu yazınız. Girdi yalnızca A, T, G ve C karakterlerinden oluşur; küçük harfler de kabul edilir. Sonuç büyük harfli bir string olmalıdır. Boş girdi için boş string döndürünüz.

| Girdi | Beklenen dönüş değeri |
|---|---|
| `"ATGCCG"` | `"CGGCAT"` |
| `"AAAA"` | `"TTTT"` |
| `"atgc"` | `"GCAT"` |
| `""` | `""` |

**Birlikte düşünelim:** Eşleşme kurallarını hangi veri yapısıyla temsil edebiliriz? Her nükleotidi nasıl işleyebiliriz? Dizinin yönünü nasıl tersine çevirebiliriz?

### Başarılı kontrol çıktısı

```bash
rsg-check 02-Hafta ters_kompliment
```

Doğru bir çözümde ters komplement testi için tüm test satırları `PASSED` görünür ve özet yaklaşık olarak şöyle biter:

```text
12 passed
```

Kontrol edilen temel dönüşümler şunlardır: `ATGCCG → CGGCAT`, `ATGC → GCAT`, `A → T`, `T → A`, `G → C`, `C → G`, `AAAA → TTTT`, `atgc → GCAT`, `aTgC → GCAT`, `ATGCAT → ATGCAT` ve `"" → ""`. Fonksiyonun dönüş değeri `str` olmalı ve ters komplement iki kez uygulandığında dizi büyük harfli özgün hâline dönmelidir.

## Ödev 2 — DNA dizilerinde mutasyon tanımı

**Bireysel ödev.**

Hizalanmış iki DNA dizisini karşılaştırarak nükleotid değişimlerini belirleyiniz.

![Nükleotid değişimleri](images/mutasyon-tanimi.svg)

`2_mutasyon_tanimi.py` dosyasında `mutasyonlari_belirle(referans, ornek)` fonksiyonunu yazınız. Her değişimi `konum`, `referans` ve `alternatif` anahtarlarına sahip bir sözlük olarak kaydediniz. Sonuç, pozisyona göre artan sırada bir liste olmalıdır. Pozisyonlar 1'den başlar. Küçük harfleri kabul ediniz ve sonuçtaki nükleotidleri büyük harfle döndürünüz. Yalnızca A, T, G, C içeren girdiler kullanılacaktır. Eşit olmayan uzunluklar için `None`, aynı diziler için (boş diziler dahil) `[]` döndürünüz.

```python
mutasyonlari_belirle("ATGCTA", "ATACTG")
# Beklenen dönüş değeri:
[
    {"konum": 3, "referans": "G", "alternatif": "A"},
    {"konum": 6, "referans": "A", "alternatif": "G"}
]
```

| Girdiler | Beklenen dönüş değeri |
|---|---|
| `"AT", "AT"` | `[]` |
| `"a", "g"` | `[{"konum": 1, "referans": "A", "alternatif": "G"}]` |
| `"AT", "A"` | `None` |
| `"", ""` | `[]` |

Bu uygulama yalnızca hizalanmış dizilerdeki nükleotid değişimlerini inceler; indel tespiti veya dizi hizalama yapmaz.

### Başarılı kontrol çıktısı

```bash
rsg-check 02-Hafta mutasyon_tanimi
```

Doğru bir çözümde tüm mutasyon testleri `PASSED` görünür ve özet 7 testin geçtiğini gösterir:

```text
7 passed
```

Beklenen dönüşler arasında aynı diziler için `[]`, eşit olmayan uzunluklar için `None`, küçük veya karışık harfli girdilerde büyük harfli sonuçlar, bireysel değişimler için `konum`, `referans`, `alternatif` anahtarlarını taşıyan sözlükler ve pozisyona göre artan sıralama bulunur.

## Ödev 3 — RNA translasyonu

**Bireysel ödev.**

RNA dizisini standart genetik kodu kullanarak amino asit dizisine çeviriniz.

![RNA translasyonu](images/rna-translasyon.svg)

`3_rna_translasyon.py` dosyasında `rna_cevir(dizi)` fonksiyonunu yazınız. İlk nükleotidden başlayarak üçlü kodonları okuyunuz. Okuma çerçevesinin önceden belirlendiğini varsayınız; AUG aramanız gerekmez. Tek harfli amino asit kodlarını string olarak döndürünüz. İlk dur kodonunda durunuz ve dur kodonunu sonuca eklemeyiniz. Sondaki eksik kodonları yok sayınız. Küçük harfleri kabul ediniz. Boş girdi için boş string döndürünüz. Yalnızca A, U, G, C içeren girdiler kullanılacaktır.

Kodon tablosunu Python dosyasının içine kopyalamak yerine, aşağıdaki TSV dosyasını indirip kişisel ödev deponuzda `02-Hafta/data/kodon_tablosu.tsv` konumuna kaydediniz:

- [kodon_tablosu.tsv dosyasını indir](data/kodon_tablosu.tsv)

Dosyanın her satırında bir kodon ve amino asit karşılığı gerçek bir tab karakteriyle ayrılmıştır. `3_rna_translasyon.py` dosyası bu dosyayı okuyarak `KODON_TABLOSU` sözlüğünü oluşturmalıdır. Dur kodonları dosyada `*` ile gösterilmiştir.

| Girdi | Beklenen dönüş değeri |
|---|---|
| `"AUGGCUUUUUAA"` | `"MAF"` |
| `"AUGUAGGCU"` | `"M"` |
| `"AUGUGA"` | `"M"` |
| `"AUGGC"` | `"M"` |
| `"auggcu"` | `"MA"` |
| `"GCU"` | `"A"` |
| `"UAA"` | `""` |
| `""` | `""` |

### Başarılı kontrol çıktısı

```bash
rsg-check 02-Hafta rna_translasyon
```

Doğru bir çözümde tüm kodon, dur kodonu, küçük harf, eksik kodon ve boş dizi testleri `PASSED` görünür ve özet 71 testin geçtiğini gösterir:

```text
71 passed
```

Örnek beklenen dönüşler: `AUGGCU → "MA"`, `AUGUAGGCU → "M"`, `AUGUGA → "M"`, `AUGGC → "M"`, `auggcu → "MA"`, `GCU → "A"`, `UAA → ""` ve `"" → ""`. Ayrıca standart genetik koddaki 61 sense kodonunun her biri bağımsız olarak kontrol edilir.

## Ödev 4 — GC oranı

**Derste birlikte çözülecek örnek.**

![GC oranı](images/gc-orani.svg)

DNA dizisindeki G ve C nükleotidlerinin toplam nükleotid sayısına oranını yüzde olarak hesaplayınız. `4_gc_orani.py` dosyasında `gc_orani_hesapla(dizi)` fonksiyonunu yazınız. Küçük harfleri kabul ediniz, sonucu `float` olarak döndürünüz ve boş dizi için `0.0` döndürünüz.

```text
GC oranı = (G ve C nükleotidlerinin sayısı / toplam nükleotid sayısı) × 100
```

| Girdi | Beklenen dönüş değeri |
|---|---:|
| `"ATGC"` | `50.0` |
| `"GGCC"` | `100.0` |
| `"ATAT"` | `0.0` |
| `"atgc"` | `50.0` |
| `""` | `0.0` |

Örnek kontrol komutu:

```bash
rsg-check 02-Hafta gc_orani
```

## Ödevlerin kontrolü ve teslimi

`rsg-check` paketini kurduktan sonra komutları kişisel ödev deponuzun kök dizininden çalıştırınız:

```bash
python -m pip install --upgrade \
  "git+https://github.com/RSG-Turkiye/uygulamali-biyoinformatik.git#subdirectory=assessment"
```

Kişisel deponuzun `02-Hafta/` klasöründe:

```bash
rsg-check 02-Hafta ters_kompliment
rsg-check 02-Hafta mutasyon_tanimi
rsg-check 02-Hafta rna_translasyon
rsg-check 02-Hafta gc_orani
```

Dosya adlarındaki numaralar komutlarda kullanılmaz; komutlar ödev tanımlayıcılarını kullanır. Örneğin `ters_kompliment` komutu `1_ters_kompliment.py` dosyasını kontrol eder. Tüm ödevleri kontrol etmek için `rsg-check 02-Hafta` komutunu kullanınız. Fonksiyonlar sonuçları `return` ile döndürmelidir. Kullanıcı girdisi ve ekrana yazdırma işlemlerini `main()` içinde tutunuz; dosya içe aktarıldığında bu işlemler çalışmamalıdır.

Başarılı bir kontrolde her test ayrı satırda `PASSED` durumuyla görünür:

```text
test_ters_kompliment[ATGCCG-CGGCAT] PASSED
test_ters_kompliment[atgc-GCAT] PASSED
12 passed
```

`FAILED` ilgili davranışın beklenen sonuçla uyuşmadığını gösterir. `Dosya bulunamadı` mesajı dosya adının veya klasör yolunun yanlış olduğunu; `Gerekli fonksiyon bulunamadı` mesajı ise fonksiyon adının veya tanımının eksik olduğunu gösterir.

Başarılı testleri kendi bilgisayarınızda kontrol edebilirsiniz. İkinci hafta çalışması sırasında anlamadığınız noktaları derste birlikte inceleyeceğiz.

