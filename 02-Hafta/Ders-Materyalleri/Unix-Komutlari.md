# Unix terminali kısa rehberi

Terminalde yazdığınız komutlar, kabuğa (örneğin Bash) ne yapacağını söyler. Kabuk, göreli yolları terminalin o anda bulunduğu klasörden başlayarak çözer. Önce `pwd` ile konumunuzu, sonra `ls` ile o klasörde neler olduğunu görebilirsiniz.

## macOS, Linux ve Windows'ta terminal

**macOS** Unix tabanlıdır. **Linux** ise Unix benzeri bir sistemdir. Her ikisinde de `pwd`, `ls` ve `cd` gibi komutları VS Code'un entegre terminalinde kullanabilirsiniz. `apt` gibi paket kurulum komutları Ubuntu'ya özgüdür.

**Windows**'un kendi kabukları PowerShell ve Komut İstemi farklı komutlar ve seçenekler kullanır. Bu derste Windows'ta Linux komutlarını çalıştırmak için **WSL (Windows Subsystem for Linux)** kullanıyoruz. WSL, Windows içinde Ubuntu gibi bir Linux dağıtımını çalıştırır.

1. **Önce Windows PowerShell'i açın ve `wsl` yazıp Enter'a basın.** Bu komut kurulu varsayılan Linux dağıtımını başlatır. WSL henüz kurulu değilse [Microsoft'un kurulum adımlarını](https://learn.microsoft.com/windows/wsl/install) izleyin.
2. Ardından VS Code'da `Ctrl + Shift + P` ile Komut Paleti'ni açıp **WSL: Connect to WSL** seçeneğini çalıştırın. **Terminal → New Terminal** ile açtığınız entegre terminalde Ubuntu kabuğunu kullanarak ders komutlarını çalıştırın.

## Klasör ağacı ve yollar

Bu Linux örneğinde ödev deponuz doğrudan ev klasörünüzün altında, `~/uygulamali-biyoinformatik-odevleri/` yolundadır. Mavi kutu terminalin bulunduğu depo klasörünü gösterir. Göreli yol etiketleri bu konumdan okunur.

![Linux dosya sistemi. Terminal, /home/ogrenci altındaki uygulamali-biyoinformatik-odevleri klasöründedir. Nokta ödev deposunu gösterir. Bu konumdan iki nokta ve yaklaşık işareti öğrencinin ev klasörüne karşılık gelir. 02-Hafta ödev deposunun alt klasörüdür.](assets/unix-klasor-agaci.svg)

- `.` bulunduğunuz klasördür. Ödev deponuzun ana klasöründeyken `./02-Hafta` ikinci haftanın klasörünü, `./02-Hafta/images` ise içindeki görsel klasörünü gösterir.
- `..` bir üst klasördür. Ödev deponuzun ana klasöründen `cd ..` sizi ev klasörünüze götürür. `02-Hafta/` içinden `cd ..` sizi `uygulamali-biyoinformatik-odevleri/` klasörüne döndürür. Aynı konumdan `cd ../..` iki seviye yukarı çıkarak ev klasörünüze gider.
- `~` oturum açtığınız kullanıcının ev klasörünün kısaltmasıdır. Bu örnekte `/home` ev klasörlerinin bulunduğu üst dizindir ve öğrencinin kişisel ev klasörü `/home/ogrenci` yolundadır. `cd ~` ve tek başına `cd` sizi kendi ev klasörünüze götürür.
- `/` ile başlayan mutlak yollar dosya sisteminin kökünden başlar. Örneğin `/home/ogrenci/uygulamali-biyoinformatik-odevleri/02-Hafta`, bulunduğunuz konumdan bağımsız olarak haftanın klasörünü gösterir. `ogrenci` örnek kullanıcı adıdır. Kendi bilgisayarınızda ödev deponuzun tam yolunu görmek için `cd ~/uygulamali-biyoinformatik-odevleri` ve ardından `pwd` çalıştırın.

## Derste kullanılan komutlar

| Komut | Ne yapar? | Örnek |
| --- | --- | --- |
| `pwd` | Bulunduğunuz klasörün tam yolunu gösterir. | `pwd` |
| `clear` | Terminal ekranındaki önceki çıktıları temizler. | `clear` |
| `ls` | Klasör içeriğini listeler. | Depo içinde `ls` veya `ls 02-Hafta` |
| `cd` | Terminalin çalışma klasörünü değiştirir. | Depo içinde `cd 02-Hafta`, geri dönmek için `cd ..` |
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
