# Unix terminali kısa rehberi

Terminalde yazdığınız komutlar, kabuğa (örneğin Bash) ne yapacağını söyler. Kabuk, göreli yolları terminalin o anda bulunduğu klasörden başlayarak çözer. Önce `pwd` ile konumunuzu, sonra `ls` ile o klasörde neler olduğunu görebilirsiniz.

## Klasör ağacı ve yollar

Bu Linux örneğinde çizgiler üst klasörleri alt klasörlerine bağlar. Mavi kutu terminalin bulunduğu `02-Hafta/` klasörünü gösterir. Göreli yol etiketleri bu konumdan okunur.

![Linux dosya sistemi. Kök dizindeki etc, home ve tmp klasörleri kardeştir. Terminal 02-Hafta klasöründedir. .. ödev klasörünü, ../.. Workshops klasörünü, ~ ise ogrenci ev klasörünü gösterir.](assets/unix-klasor-agaci.svg)

- `.` bulunduğunuz klasördür. `./images` bu klasörün içindeki `images` klasörünü gösterir.
- `..` bir üst klasördür. `../..` iki seviye yukarı çıkar. `../01-Hafta` önce üst klasöre çıkar, sonra kardeş klasör olan `01-Hafta`ya girer.
- `~` oturum açtığınız kullanıcının ev klasörünün kısaltmasıdır. Bu örnekte `/home` ev klasörlerinin bulunduğu üst dizindir ve öğrencinin kişisel ev klasörü `/home/ogrenci` yolundadır. `cd ~` ve tek başına `cd` sizi kendi ev klasörünüze götürür.
- `/` ile başlayan mutlak yollar dosya sisteminin kökünden başlar. Örneğin `/home/ogrenci/Workshops/odevler/02-Hafta` aynı klasörü bulunduğunuz konumdan bağımsız olarak gösterir. Kullanıcı adı ve klasör adları örnektir. Kendi bilgisayarınızda ev klasörünün tam yolunu görmek için `cd ~` ve ardından `pwd` çalıştırın.

## Derste kullanılan komutlar

| Komut | Ne yapar? | Örnek |
| --- | --- | --- |
| `pwd` | Bulunduğunuz klasörün tam yolunu gösterir. | `pwd` |
| `ls` | Klasör içeriğini listeler. | `ls` veya `ls ../01-Hafta` |
| `cd` | Terminalin çalışma klasörünü değiştirir. | `cd ..` veya `cd ~/Workshops` |
| `mkdir` | Yeni klasör oluşturur. | `mkdir terminal-alistirma` |
| `touch` | Dosya yoksa boş bir dosya oluşturur. Varsa zaman bilgilerini günceller. | `touch notlar.txt` |
| `rm` | Belirtilen dosyayı siler. Terminalde silinen dosya genellikle çöp kutusuna gitmez. | `rm -i notlar.txt` silmeden önce onay sorar. |
| `tree` | Klasörleri ve dosyaları ağaç biçiminde gösterir. | `tree -L 2 .` iki seviye gösterir. |
| `code` | Belirtilen klasörü VS Code'da açar. | `code .` mevcut klasörü, `code ..` üst klasörü açar. |

`tree` kurulu olmalıdır. `code` için VS Code'un komut satırı aracı kabuğun komut arama yolunda (PATH) bulunmalıdır. `code .` editörü açar ve terminalin bulunduğu klasör aynı kalır.

### Kısa alıştırma

Ev klasörünüzde `terminal-alistirma` adı kullanılmıyorsa şu komutları sırayla çalıştırın:

```bash
cd ~
mkdir terminal-alistirma
cd terminal-alistirma
touch notlar.txt
pwd
ls
code .
```

`pwd` yeni klasörün yolunu, `ls` ise `notlar.txt` dosyasını gösterir. Klasöre dönüp yalnızca oluşturduğunuz deneme dosyasını silmek isterseniz `rm -i notlar.txt` kullanın.

[Notebook'tan Python betiğine](README.md) · [Git ve GitHub kullanım rehberi](../Odevler/Git-Kullanim-Rehberi.md)
