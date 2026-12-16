# Hafta 2 ders materyalleri

[Python programlama notebook'u](Ders-2-Python-Programlama.ipynb) · [Unix terminali kısa rehberi](Unix-Komutlari.md)

## Notebook'tan Python betiğine

Derste Python'u Jupyter notebook'unda (`.ipynb`) hücre hücre çalıştırdık. Ödevde ise kodu VS Code'da bir Python betiğine (`.py`) yazıp kaydedecek ve terminalden çalıştıracağız. Python kodu iki ortamda da aynı şekilde yazılır. Çalıştırma biçimi ve çıktının göründüğü yer değişir.

| | Notebook (`.ipynb`) | Python betiği (`.py`) |
| --- | --- | --- |
| Nasıl çalışır? | Kod hücresini seçip **Shift+Enter** ile çalıştırırsınız. | Dosyayı kaydedip terminalde `python3 dosya_adi.py` komutunu çalıştırırsınız. |
| Değişkenler nerede kalır? | Aynı çekirdek (kernel) çalıştığı sürece önceki hücrelerin değişkenleri bellekte kalır. | Her komut yeni bir Python süreci başlatır ve betiği baştan çalıştırır. |
| Çıktı nerede görünür? | Hücrenin altında. Hücrenin sonundaki tek başına bir ifade de görüntülenebilir. | Aynı terminalde. Örneğin bir değeri görmek için `print()` kullanırsınız. |

### Aynı kodu iki yerde çalıştırın

Notebook'ta ilk hücreye `mesaj = "Merhaba, Python!"`, ikinci hücreye `print(mesaj)` yazın. İlk hücreyi, ardından ikinciyi çalıştırın. İkinci hücre ilk hücrede tanımlanan `mesaj` değişkenini kullanır. Çekirdeği yeniden başlatırsanız önce tanımı çalıştırmanız gerekir.

![Notebook örneğinin görünümü. İlk hücre mesajı tanımlıyor, ikinci hücre mesajı yazdırıyor. Çıktı ikinci hücrenin altında.](assets/python/notebook-hucreleri.svg)

VS Code'da bir çalışma klasörüne `merhaba.py` adlı bir dosya kaydedin ve iki satırı sırayla aynı dosyaya yazın:

```python
mesaj = "Merhaba, Python!"
print(mesaj)
```

**Terminal → New Terminal** ile terminali açın. `pwd` ile terminalin hangi klasörde olduğunu kontrol edin. Gerekirse `cd` ile betiğin bulunduğu klasöre geçin. `ls` çıktısında `merhaba.py` görünüyorsa şu komutu yazıp **Enter**'a basın:

```bash
python3 merhaba.py
```

![Terminalde merhaba.py dosyasının ls ile doğrulanması ve python3 merhaba.py komutunun ürettiği Merhaba, Python! çıktısı](assets/python/terminal-betik.png)

Komutun ilk sözcüğü olan `python3`, Python 3 yorumlayıcısını başlatır. Boşluktan sonraki `merhaba.py`, Python'a çalıştıracağı dosyayı söyler. Bu örnekte dosya adı göreli bir yoldur ve Python dosyayı terminalin bulunduğu klasörde arar. Ödev deponuzun ana klasöründen bir alt klasördeki betiği çalıştırmak için `python3 02-Hafta/1_ters_kompliment.py` gibi bir yol verebilirsiniz. Terminal örneklerinde `$` işareti komut istemini gösterir. Komutu yazarken `$` işaretini kopyalamayın.

### Ödev betiğinin ilk ve son satırları

Ödevde `.py` dosyasının ilk satırına `#!/usr/bin/env python3` yazın. Buna **shebang** denir. Unix, dosyayı doğrudan çalıştırdığınızda (örneğin çalıştırma izni olan bir dosyayı `./merhaba.py` ile açtığınızda) bu satırdan hangi yorumlayıcıyı kullanacağını öğrenir. `python3 merhaba.py` komutunda ise yorumlayıcıyı komutta zaten seçmiş olursunuz.

Dosyanın en altında `if __name__ == "__main__":` kontrolünü ve bir girinti içeride `main()` çağrısını yazın. Python, betiği doğrudan çalıştırdığınızda özel `__name__` değişkenine `"__main__"` değerini verir. Koşul doğru olur ve `main()` çalışır. `rsg-check` dosyayı içe aktardığında `__name__` farklı bir değer taşır. Böylece test aracı ödev fonksiyonunu çağırabilir ve terminalde girdi bekleyen `main()` kendiliğinden çalışmaz.

Önceki `merhaba.py` örneğinin ödev düzenine uyarlanmış hâli:

```python
#!/usr/bin/env python3
"""Kısa bir selamlama üretir ve ekrana yazdırır."""


def selamlama():
    return "Merhaba, Python!"


def main():
    print(selamlama())


if __name__ == "__main__":
    main()
```

### Ödevde çalıştırma ve kontrol

- Kişisel ödev deponuzun kök klasöründeyken `python3 02-Hafta/1_ters_kompliment.py` ile betiği doğrudan çalıştırabilirsiniz. Betik bir girdi isterse terminale yazıp **Enter**'a basın.
- `rsg-check 02-Hafta ters_kompliment` aynı dosyadaki ödev fonksiyonunu otomatik olarak test eder. `return` ile fonksiyonun sonucunu döndürün, kullanıcı girdisini ve ekrana yazdırmayı `main()` içinde tutun. Böylece test aracı fonksiyonu içe aktarırken betiğin etkileşimli bölümü çalışmaz.

[Hafta 2 ödev yönergeleri](../Odevler/README.md) · [Unix terminali kısa rehberi](Unix-Komutlari.md)
