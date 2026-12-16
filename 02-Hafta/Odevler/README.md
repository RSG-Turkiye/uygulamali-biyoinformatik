# Hafta 2 Ödevleri — Python temelleri

Git ve GitHub ile çalışma akışı için [Git ve GitHub kullanım rehberine](Git-Kullanim-Rehberi.md) bakınız.

Teslim README'sini hazırlamak için [README şablonunu](README-sablon.md) kopyalayın. Şablondaki `text` kod bloklarına terminalde aldığınız gerçek kontrol çıktısını yapıştırın; ekran görüntüsü eklemeniz gerekmez.

Ödev betiğini ilk kez çalıştırmadan önce [Notebook'tan Python betiğine](../Ders-Materyalleri/README.md) ve [Unix terminali kısa rehberine](../Ders-Materyalleri/Unix-Komutlari.md) göz atabilirsiniz.

Bu klasördeki ödevler, öğrencilerin kendi ödev depolarında çalıştırması ve geliştirmesi için hazırlanmıştır. Python ve Jupyter uygulaması, ilk haftadaki kurulum çalışmasından sonra burada başlayacaktır.

> **Bu sayfadaki `rsg-check 02-Hafta …` komutlarını ödev deponuzun ana klasörü olan `uygulamali-biyoinformatik-odevleri/` içinde çalıştırın.** Terminalde `02-Hafta/` klasörünün içindeyseniz önce `cd ..` ile bir üst klasöre çıkın. [Kurulum ve kontrol adımları](#ödevlerin-kontrolü-ve-teslimi)

## Dersten önce hazırlık

Zamanı olan katılımcıların, ikinci hafta buluşmasından önce [Python programlama notebook'unu](../Ders-Materyalleri/Ders-2-Python-Programlama.ipynb) baştan sona incelemesi önerilir. Notebook'u çalıştırmak zorunlu değildir; amaç konu başlıklarına ve örneklere önceden göz atmaktır. Anlaşılmayan yerleri ikinci hafta birlikte ele alacağız.

## `uygulamali-biyoinformatik-odevleri` depo yapısı

Hafta 2 için `uygulamali-biyoinformatik-odevleri/` klasöründe aşağıdaki dosya ve klasörlerin bulunması beklenir:

![Hafta 2 ödev deposu beklenen dosya yapısı](images/ders-01-odev-depo-yapisi.png)

```text
uygulamali-biyoinformatik-odevleri/
├── 02-Hafta/
│   ├── images/
│   ├── 2_mutasyon_tanimi.py
│   ├── README.md
│   ├── 3_rna_translasyon.py
│   ├── 1_ters_kompliment.py
│   └── 4_gc_orani.py
├── .gitignore
├── README.md
└── uygulamali-biyoinformatik-odevleri.code-workspace
```

## Dosya ve klasörlerin amacı

- `02-Hafta/`: Hafta 2 ödevlerine ait dosyalar.
- `02-Hafta/images/`: Ödev açıklamalarında kullanılacak görseller.
- `2_mutasyon_tanimi.py`: Mutasyon tanımlama ödevi için Python betiği.
- `3_rna_translasyon.py`: RNA dizisini amino asit dizisine çevirme ödevi için Python betiği.
- `1_ters_kompliment.py`: DNA dizisinin ters komplementini bulma ödevi için Python betiği.
- `4_gc_orani.py`: DNA dizisinin GC oranını hesaplama ödevi için Python betiği.
- `.gitignore`: Git tarafından izlenmemesi gereken geçici dosyaları ve yerel çalışma dosyalarını belirtir.
- `02-Hafta/README.md`: Hafta 2 ödevlerinin açıklaması ve çalışma yönergeleri.
- `02-Hafta/README-sablon.md`: Teslim README'si için kopyalanabilir şablon. Kopyaladıktan sonra dosyanın adını `README.md` yapın.
- Kök `README.md`: Kişisel ödev deposunun genel açıklaması.
- `uygulamali-biyoinformatik-odevleri.code-workspace`: Depoyu VS Code ile açmak için çalışma alanı dosyası.

> Bu yapı, ödev deposunun başlangıç düzenini gösterir. Dosyaların içeriği ve ödev kuralları ilgili dersin README dosyasında açıklanır.

`__pycache__/` klasörlerini depo yapısına eklemeyin ve Git'e göndermeyin. Bu klasörler Python tarafından otomatik oluşturulan geçici dosyaları içerir; `.gitignore` dosyasında `__pycache__/` kuralıyla yok sayılmalıdır.

## Kontrol

`uygulamali-biyoinformatik-odevleri/` klasöründe aşağıdaki komutla yapınızı kontrol edebilirsiniz:

```bash
tree -L 5
```

Çıktınız yukarıdaki yapıyla aynı olmalı; dosya adlarında Türkçe karakter veya boşluk kullanmayın.

## Kod dosyalarının temel yapısı

Ödev dosyalarınızda aşağıdaki Python yapısını kullanınız:

- **Shebang:** Dosyanın ilk satırına `#!/usr/bin/env python3` yazınız. Dosya Unix'te doğrudan çalıştırıldığında bu satır Python 3 yorumlayıcısını seçer.
- **Fonksiyon docstring'leri:** Docstring, bir fonksiyonun ne yaptığını açıklayan metindir. Fonksiyon gövdesinin ilk satırına, üç tırnak (`"""..."""`) içinde ve doğru girintiyle yazılır; bu konumda Python docstring'i olarak tanır. Fonksiyonun amacını, girdisini ve dönüş değerini kısaca açıklayınız. Örneğin:

  ```python
  def ters_kompliment(dizi):
      """DNA dizisinin ters komplementini döndürür."""
      # Çözümünüzü buraya yazın.
      return ...
  ```

  Docstring dosyanın en üstünde, shebang satırının altında bağımsız bir açıklama olarak değil, açıklanan fonksiyonun içinde bulunmalıdır.
- **`main()`:** Kullanıcı girdisi alma ve ekrana yazdırma gibi çalıştırma işlemlerini bu fonksiyon içinde tutunuz.
- **`if __name__ == "__main__":`:** Bu kontrolü dosyanın sonuna yazınız. Altındaki girintili `main()` çağrısı, betiği doğrudan çalıştırdığınızda kullanıcı etkileşimini başlatır. Test aracı dosyayı içe aktardığında koşul yanlış olur.
- **`return` ve `print()`:** Fonksiyonlar analiz sonucunu `return` ile çağıran koda vermelidir. `print()` yalnızca sonucu ekrana gösterir; bir değeri geri döndürmez.

[Tam betik örneği](../Ders-Materyalleri/README.md#ödev-betiğinin-ilk-ve-son-satırları)

### Bu ders için kodlama yaklaşımı

Bu ilk ödevlerde algoritmanın adımlarını açıkça görebilmek için temel Python yapılarını kullanınız. Özellikle karakterleri ve dizileri `for` veya `while` döngüleriyle tek tek işleyiniz. Sözlükler, koşullar, `range()`, `.upper()`, `len()`, `append()` ve temel string dilimleme kullanılabilir.

## Ödev 1 — DNA dizisinin ters komplementi

**Derste birlikte çözülecek örnek.**

DNA'nın iki zinciri antiparaleldir. A ile T, G ile C eşleşir. Bir dizinin ters komplementi, tamamlayıcı dizinin 5′ → 3′ yönünde yazılmasıyla elde edilir.

![DNA ters komplementi](images/ters-komplement.svg)

`1_ters_kompliment.py` dosyasında `ters_kompliment(dizi)` fonksiyonunu yazınız. Girdi yalnızca A, T, G ve C karakterlerinden oluşur; küçük harfler de kabul edilir. Sonuç büyük harfli bir string olmalıdır. Boş girdi için boş string döndürünüz.

### Başlangıç şablonu

`1_ters_kompliment.py` dosyasına bu şablonu kopyalayın. Fonksiyonun içine çözümünüzü yazın ve `return ...` satırındaki `...` yerine hesapladığınız sonucu döndürün.

```python
#!/usr/bin/env python3

def ters_kompliment(dizi):
    """DNA dizisinin ters komplementini döndürür."""
    # Çözümünüzü buraya yazın.
    # Ters komplementi büyük harfli bir str olarak döndürün.
    return ...


def main():
    dizi = input("DNA dizisi: ")
    print(ters_kompliment(dizi))


if __name__ == "__main__":
    main()
```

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

### Başlangıç şablonu

`2_mutasyon_tanimi.py` dosyasına bu şablonu kopyalayın. Fonksiyonun içine çözümünüzü yazın ve `return ...` satırındaki `...` yerine hesapladığınız sonucu döndürün.

```python
#!/usr/bin/env python3

def mutasyonlari_belirle(referans, ornek):
    """Hizalanmış iki DNA dizisindeki değişimleri döndürür."""
    # Çözümünüzü buraya yazın.
    # Değişimlerin listesini, uzunluklar farklıysa None döndürün.
    return ...


def main():
    referans = input("Referans DNA dizisi: ")
    ornek = input("Örnek DNA dizisi: ")
    print(mutasyonlari_belirle(referans, ornek))


if __name__ == "__main__":
    main()
```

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

### Başlangıç şablonu

`3_rna_translasyon.py` dosyasına bu şablonu kopyalayın. Fonksiyonun içine çözümünüzü yazın ve `return ...` satırındaki `...` yerine hesapladığınız sonucu döndürün.

```python
#!/usr/bin/env python3
# Aşağıdaki KODON_TABLOSU sözlüğünü buraya ekleyin.


def rna_cevir(dizi):
    """RNA dizisini amino asit dizisine çevirir."""
    # Çözümünüzü buraya yazın.
    # Amino asit dizisini str olarak döndürün.
    return ...


def main():
    dizi = input("RNA dizisi: ")
    print(rna_cevir(dizi))


if __name__ == "__main__":
    main()
```

Standart genetik kod sözlüğü (dur kodonları `*` ile gösterilmiştir):

```python
KODON_TABLOSU = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "UAU": "Y", "UAC": "Y", "UAA": "*", "UAG": "*",
    "UGU": "C", "UGC": "C", "UGA": "*", "UGG": "W",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}
```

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

### Başlangıç şablonu

`4_gc_orani.py` dosyasına bu şablonu kopyalayın. Fonksiyonun içine çözümünüzü yazın ve `return ...` satırındaki `...` yerine hesapladığınız sonucu döndürün.

```python
#!/usr/bin/env python3

def gc_orani_hesapla(dizi):
    """DNA dizisinin GC yüzdesini döndürür."""
    # Çözümünüzü buraya yazın.
    # GC yüzdesini float olarak döndürün.
    return ...


def main():
    dizi = input("DNA dizisi: ")
    print(gc_orani_hesapla(dizi))


if __name__ == "__main__":
    main()
```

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

### Teslim README'sini hazırlama

1. Bu klasördeki [`README-sablon.md`](README-sablon.md) dosyasını kişisel ödev deponuzdaki `02-Hafta/` klasörüne kopyalayın.
2. Kopyanın adını `README.md` yapın. Kişisel deponuzda zaten `02-Hafta/README.md` varsa, şablonun içeriğini onunla birleştirin.
3. Adınızı, çalışma ortamınızı ve kısa açıklamalarınızı doldurun.
4. `rsg-check` komutlarını çalıştırın ve terminal çıktısını seçip kopyalayarak ilgili `text` kod bloğuna yapıştırın.

Terminal çıktısını metin olarak eklemek ekran görüntüsünden daha erişilebilirdir: aranabilir, kopyalanabilir ve görüntü dosyası taşımayı gerektirmez. Ekran görüntüsü eklemek zorunlu değildir.

#### VS Code'da çıktı kopyalama

- **Windows + WSL:** VS Code'un WSL terminalinde komutu çalıştırın. Terminal çıktısını fareyle seçip `Ctrl+C` ile kopyalayın; README'deki kod bloğuna `Ctrl+V` ile yapıştırın.
- **macOS:** VS Code terminalinde çıktıyı seçip `⌘C` ile kopyalayın; README'ye `⌘V` ile yapıştırın.
- Uzun çıktılarda terminale sağ tıklayıp **Select All** ve ardından kopyalama seçeneğini kullanabilirsiniz. Yalnızca test sonucunu ve özet satırlarını koymak da yeterlidir.

#### İsteğe bağlı ekran görüntüsü ekleme

Ekran görüntüsü eklemek zorunlu değildir. Yine de eklemek isterseniz dosyayı depo içindeki `02-Hafta/images/` klasörüne kaydedin veya kopyalayın; ardından README'ye şu biçimde bağlayın:

```markdown
![Kontrol çıktısı](images/kontrol-ciktisi.png)
```

macOS'ta Finder'dan dosyayı VS Code Explorer'da açık olan `02-Hafta/images/` klasörüne sürükleyip bırakmak genellikle çalışır. Windows + WSL'de VS Code uzak WSL penceresinde çalıştığı için sürükle-bırak her kurulumda aynı şekilde çalışmayabilir; bu yüzden metin çıktısını kullanmanızı öneriyoruz. Görsel gerekiyorsa Windows Gezgini'nde adres çubuğuna `\\wsl$` yazıp dağıtımınızı ve depo klasörünü açarak dosyayı `02-Hafta/images/` içine kopyalayabilirsiniz.

### `rsg-check` kurulumu

Komutları **VS Code'un entegre terminalinde** çalıştırın. Kurulum için Git ve Python 3.9 veya üzeri gerekir. Aşağıdaki seçeneklerden kullandığınız ortama uygun olanı izleyin.

#### macOS — Conda veya sanal ortam kullanmıyorsanız

**Önce `pip`'i güncelleyin, ardından aynı `python3` ile GitHub'dan ödev kontrol aracını kurun.** Bu sıra, atölyede macOS'un Komut Satırı Geliştirici Araçları ile gelen Python 3.9.6 üzerinde çalıştı.

```bash
python3 -m pip install --user --upgrade pip
python3 -m pip install --user --upgrade "git+https://github.com/RSG-Turkiye/uygulamali-biyoinformatik.git#subdirectory=assessment"
python3 -m pip show rsg-check
rsg-check --help
```

`pip show` paket bilgilerini gösteriyor ve `rsg-check` için `command not found` alıyorsanız, Python'un kullanıcı komut dizinini bu terminalin `PATH` değişkenine ekleyin:

```bash
export PATH="$(python3 -m site --user-base)/bin:$PATH"
rsg-check --help
```

Bu işlem sorunu çözerse ve zsh kullanıyorsanız, aynı `export` satırını `~/.zshrc` dosyanıza bir kez ekleyin. Böylece sonraki terminallerde de geçerli olur.

`pip show` paketi bulamıyorsa, kurulum çıktısındaki hatayı kontrol edin ve kurulumu aynı `python3 -m pip` ile yapın. `python3 rsg-check` komutu, `rsg-check` adında yerel bir Python dosyası arar. Kurulu paketi Python üzerinden çalıştırmak için `python3 -m rsg_check --help` kullanabilirsiniz.

#### Windows + WSL (Ubuntu) — Conda kullanmıyorsanız

VS Code içinde WSL'ye bağlanın ve entegre terminalin Ubuntu'da açıldığını doğrulayın. **`pipx` ile bir kez kurduktan sonra her yeni terminalde `rsg-check` komutunu doğrudan çalıştırabilirsiniz.** Gerekli Python ortamını `pipx` yönetir.

```bash
sudo apt update
sudo apt install -y pipx
pipx install "git+https://github.com/RSG-Turkiye/uygulamali-biyoinformatik.git#subdirectory=assessment"
pipx ensurepath
```

`PATH` değişikliğinin uygulanması için VS Code'da yeni bir WSL terminali açın ve `rsg-check --help` ile kurulumu doğrulayın. Daha sonra ödev komutlarını `uygulamali-biyoinformatik-odevleri/` klasöründe çalıştırabilirsiniz. [pipx kurulum rehberi](https://pipx.pypa.io/stable/how-to/install-pipx.html)

### Ödevleri çalıştırma ve kontrol etme

Kontrol komutlarını **`uygulamali-biyoinformatik-odevleri/` klasöründe**, yani `02-Hafta/` klasörünün bir üstünde çalıştırın. `pwd` çıktısının sonu `uygulamali-biyoinformatik-odevleri` olmalıdır. `rsg-check`, komuttaki `02-Hafta` yolunu terminalin bulunduğu klasöre göre arar. Şu anda `02-Hafta/` içindeyseniz önce `cd ..` komutunu çalıştırın.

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

