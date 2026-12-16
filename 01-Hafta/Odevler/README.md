# Hafta 1 Ödevi — Hesaplar ve çalışma ortamı

İlk hafta Python kodu yazmıyoruz. Amaç, ikinci haftadaki uygulamaya hazır bir GitHub ve VS Code/Jupyter ortamı kurmaktır.

> **Önemli:** Bu sayfadaki terminal komutlarının tamamını VS Code'un içindeki entegre terminalde çalıştırın. Ayrı bir Windows Terminali, macOS Terminali veya başka bir bağımsız terminal açmanız gerekmez. VS Code'da **Terminal → New Terminal** menüsünü kullanarak terminali açın. Windows/WSL kullanıyorsanız terminalin WSL içinde açıldığını doğrulayın.

## 1. GitHub hesabı ve öğrenci avantajları

1. [GitHub hesabı oluşturun](https://github.com/signup).
2. **[GitHub Education — Student ve öğrenci avantajlarına başvuru videosunu baştan sona izleyin](https://youtu.be/Lak1VPfxb5c).** Video, GitHub Education — Student başvurusunun ve öğrenci avantajlarının nasıl alınacağını adım adım gösterir; başvurunuzu videodaki adımları izleyerek yapın.
3. Başvurunun onaylandığını gösteren ekranın ekran görüntüsünü saklayın.

Öğrenci başvurusu onaylandığında yararlanabileceğiniz avantajlar arasında şunlar bulunur:

- GitHub hesabında daha gelişmiş özellikler
- Özel depoları kullanma
- GitHub Codespaces kullanım hakkı
- GitHub Copilot için öğrenci erişimi
- GitHub Education paketindeki iş ortağı araçları ve öğrenci teklifleri

Başvuru ekranındaki güncel düğme ve koşullar ile sunulan avantajların güncel listesini her zaman GitHub Education sayfasından kontrol edin.

## 2. Git kurulumu

Git, ders deposunu ve ödevlerinizi yönetmek için gereklidir. İşletim sisteminize uygun bölümü uygulayın; komutları VS Code'un alt kısmında açılan entegre terminale yazın.

### Windows + WSL

VS Code'da WSL ortamına bağlandıktan sonra (ayrıntılar için [Windows/WSL kullanıcıları](#windowswsl-kullanıcıları) bölümüne bakın), WSL terminalinde şu komutları çalıştırın:

```bash
sudo apt update
sudo apt install git -y
git --version
```

`git version ...` benzeri bir çıktı görürseniz kurulum tamamlanmıştır. Git ilk kez kullanılacaksa, kendi bilgilerinizle aşağıdaki ayarları da yapın:

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "GitHub hesabınızda doğruladığınız e-posta"
```

### macOS

VS Code'un entegre macOS terminalinde aşağıdaki komutu çalıştırın:

```bash
xcode-select --install
```

Açılan pencerede **Install** seçeneğini onaylayın. Kurulum tamamlandıktan sonra VS Code terminaline dönüp Git'in kurulduğunu kontrol edin:

```bash
git --version
```

İlk kez kullanılacaksa, kendi bilgilerinizle şu ayarları da yapın:

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "GitHub hesabınızda doğruladığınız e-posta"
```

## 3. VS Code ve Python kurulumu

Mac kullanıcıları için Terminal'i açın (`⌘ + Space` → `Terminal`) ve kurulumdan sonra şu komutlarla kontrol edin:

```bash
python3 --version
code --version
```

`code` bulunamıyorsa VS Code'da `⌘ + Shift + P` → **Shell Command: Install 'code' command in PATH** seçeneğini çalıştırın. Windows ve Linux kullanıcıları da VS Code'un kurulumunda **Add to PATH** seçeneğini etkinleştirmelidir.

Türkçe yardımcı video: [Python ve Visual Studio Code kurulumu](https://www.youtube.com/watch?v=Pf1HTsE1kQ8).

## 4. VS Code eklentileri

Eklentiler, web sayfasından değil VS Code programının içinden kurulacaktır.

### Eklenti ekranını açma

1. VS Code'u açın.
2. Sol taraftaki dört kare simgesine (**Extensions**) tıklayın. Simgeyi bulamıyorsanız `Ctrl + Shift + X` kısayolunu kullanın.

![VS Code'da Extensions simgesinin yeri](images/kurulum/extensions-simge.png)
3. Sol üstteki arama kutusuna eklentinin adını yazın.
4. Sonuçlar listesinden doğru eklentiyi seçin ve sağdaki **Install** düğmesine tıklayın.

### Kurulacak eklentiler

Her eklentiyi tek tek arayın. Sonuçta yayımlayan kişinin **Microsoft** olduğundan emin olun:

1. Arama kutusuna `Python` yazın ve Microsoft'un **Python** eklentisini seçin.

![Python eklentisi arama sonucu](images/kurulum/python-arama.png)

2. Eklenti sayfasındaki **Install** düğmesine tıklayın.

![Python eklentisi detay sayfası](images/kurulum/python-eklenti-detay.png)
3. Aynı işlemi `Jupyter` için tekrarlayın.
4. Windows/WSL kullanıyorsanız `WSL` aratıp Microsoft'un **WSL** eklentisini de kurun.
5. **`Material Icon Theme` eklentisini aratıp kurun ve etkinleştirin.** Kurduktan sonra `Ctrl + Shift + P` (`macOS: ⌘ + Shift + P`) → **Preferences: File Icon Theme** → **Material Icon Theme** seçeneğini belirleyin.

Eklenti daha önce kurulmuşsa **Install** yerine **Disable** ve **Uninstall** düğmeleri görünür. Bu, eklentinin zaten kurulu olduğu anlamına gelir; tekrar kurmanız gerekmez.

Eklentileri kurduktan sonra VS Code'u yeniden başlatın.

### Windows/WSL kullanıcıları

WSL kullanıyorsanız VS Code'da `Ctrl + Shift + P` → **WSL: Connect to WSL** seçeneğiyle WSL ortamına bağlanın. VS Code'un varsayılan terminali henüz WSL değilse:

1. `Ctrl + Shift + P` → **Terminal: Select Default Profile** seçeneğini açın.
2. Listeden kullandığınız **WSL** dağıtımını (ör. Ubuntu) seçin.
3. **Terminal: Create New Terminal** komutuyla yeni bir terminal açarak terminalin WSL içinde başladığını doğrulayın.

WSL kurulumu veya dağıtımı bilgisayarınızda yoksa, önce Windows'un WSL kurulumunu tamamlayın; bu bölüm macOS/Linux kullanıcıları için gerekli değildir.

## 5. Jupyter ortamı ve kernel oluşturma

Ders deposunu VS Code'da açın. Terminalde depo kökünde aşağıdaki komutları çalıştırın:

### macOS/Linux

VS Code'un üst çubuğundaki terminal/panel simgesine tıklayın. Terminal ekranın alt kısmında açılır; komutları bu alana yazın.

![VS Code'da terminal panelini açma](images/kurulum/terminal-paneli.png)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyter ipykernel
```

### Windows + WSL

VS Code'un alt kısmında açılan WSL terminaline aşağıdaki komutları yazın:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyter ipykernel
```

Bu kurulum WSL içindeki Python ortamına yapılır. Windows tarafındaki Python kurulumundan ayrı olabilir.

Ardından `02-Hafta/Ders-Materyalleri/Ders-2-Python-Programlama.ipynb` dosyasını açın. Sağ üstte **Select Kernel** → **Python Environments** → `.venv` seçin. Bir hücredeki ▶ düğmesine basarak çalıştığını doğrulayın.

Kernel görünmüyorsa `⌘ + Shift + P` → **Python: Select Interpreter** ile önce `.venv` ortamını seçin; sonra notebook'a dönüp kernel'i tekrar seçin. VS Code'un resmi açıklamasında da ortam yoksa **Python: Create Environment** komutunun kullanılabileceği belirtilir: [Jupyter kernel yönetimi](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management).

Video: [Jupyter Notebooks in VS Code — kurulum ve kullanım](https://www.youtube.com/watch?v=9FZzw9nF8Rg). Video İngilizce olsa da kurulum ekranlarını takip edebilirsiniz.

Kurulumları kendi bilgisayarınızda tamamlayıp ikinci hafta buluşmasına hazır gelmeniz yeterlidir. Şifre, öğrenci belgesi veya kişisel erişim anahtarı kimseyle paylaşmayın. Python ödevleri ve notebook uygulaması **Hafta 2**'de başlayacaktır.
