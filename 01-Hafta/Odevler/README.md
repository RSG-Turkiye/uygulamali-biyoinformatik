# Hafta 1 Ödevi — Hesaplar ve çalışma ortamı

İlk hafta Python kodu yazmıyoruz. Amaç, ikinci haftadaki uygulamaya hazır bir GitHub ve VS Code/Jupyter ortamı kurmaktır.

> **Git kurulumu, `code .` kontrolü ve Python ortamı kurulumu için VS Code'un entegre terminalini kullanın.** Windows kullanıcıları önce Windows PowerShell'de `wsl` komutuyla Linux ortamını başlatır, ardından VS Code'a geçer.

VS Code'da **Terminal → New Terminal** menüsünü kullanın veya aşağıdaki görselde gösterilen üst çubuktaki panel simgesine tıklayıp **Terminal** sekmesini seçin. Komutları pencerenin alt kısmında açılan terminale yazın. Windows/WSL kullanıyorsanız terminalin WSL içinde açıldığını doğrulayın.

![VS Code'un üst çubuğunda terminal panelini açmak için tıklanacak simge](images/kurulum/terminal-paneli.png)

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

WSL (Windows Subsystem for Linux), Windows içinde Ubuntu gibi bir Linux dağıtımı çalıştırmanızı sağlar. **Önce Windows PowerShell'i açıp `wsl` yazın ve Enter'a basın.** Ubuntu kabuğu açılınca VS Code'a geçin. Dağıtım henüz kurulu değilse önce [Microsoft'un WSL kurulum adımlarını](https://learn.microsoft.com/windows/wsl/install) izleyin.

VS Code'da WSL ortamına bağlandıktan sonra (ayrıntılar için [Windows/WSL kullanıcıları](#windowswsl-kullanıcıları) bölümüne bakın), WSL terminalinde şu komutları çalıştırın:

```bash
sudo apt update
sudo apt install -y git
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

**Komutu çalıştırdıktan sonra macOS'un açtığı kurulum penceresini kontrol edin.** Pencereyi görmüyorsanız diğer açık pencerelerin arkasına bakın. Kurulumu başlatmak için **Yükle (Install)** düğmesine tıklayın.

![macOS'te Komut Satırı Geliştirici Araçları kurulum onayı ve Yükle düğmesi](images/kurulum/macos-komut-satiri-araclari-yukle.png)

**Lisans Sözleşmesi** penceresi açıldığında sözleşmeyi okuyun. Koşulları kabul ediyorsanız **Kabul Ediyorum (Agree)** düğmesine tıklayın.

![macOS'te Komut Satırı Araçları Lisans Sözleşmesi ve Kabul Ediyorum düğmesi](images/kurulum/macos-komut-satiri-araclari-lisans.png)

İndirme başladığında **Yazılım indiriliyor** penceresi ve ilerleme çubuğu görünür. İndirme ve kurulumun tamamlanmasını bekleyin.

![macOS'te Yazılım indiriliyor penceresi ve indirme ilerleme çubuğu](images/kurulum/macos-komut-satiri-araclari-indirme.png)

Kurulum tamamlandıktan sonra VS Code terminaline dönüp Git'in kurulduğunu kontrol edin:

```bash
git --version
```

İlk kez kullanılacaksa, kendi bilgilerinizle şu ayarları da yapın:

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "GitHub hesabınızda doğruladığınız e-posta"
```

## 3. VS Code ve Python kurulumu

### macOS'te `code .` komutunu hazırlama

**`code .` komutu terminalde çalışmalıdır.** Bu komut, terminalde bulunduğunuz klasörü VS Code'da açar.

1. VS Code'da `⌘ + Shift + P` tuşlarına basarak **Komut Paleti (Command Palette)** penceresini açın.
2. VS Code penceresinin üstünde açılan, `>` işaretiyle başlayan kutuya `shell` yazın. Arama metni ekrandaki gibi `>shell` görünür.
3. Sonuçlardan **Shell Command: Install 'code' and optionally 'copilot' commands in PATH** satırını seçin. Bazı kurulumlarda satır **Shell Command: Install 'code' command in PATH** olarak görünür.

   **↗ Sağ üstteki Komut Paleti'nde** arama kutusu `>shell` ile başlar. Kurulum komutu, ekran görüntüsündeki ikinci sonuçtur.

   ![macOS'te VS Code'un üst kısmında açık Komut Paleti, shell araması ve ikinci sıradaki Install 'code' komutu](images/kurulum/macos-code-komut-paleti.png)

4. GitHub Copilot CLI kurulumu sorulursa **No** seçeneğiyle yalnızca `code` komutunu yükleyebilirsiniz. Copilot CLI isteğe bağlıdır.
5. VS Code'da **Terminal → New Terminal** ile yeni bir terminal açın. Ders deposunun klasörüne gidip aşağıdaki komutları çalıştırın.

   ```bash
   python3 --version
   code .
   ```

Ders deposu VS Code'da açılıyorsa `code .` çalışıyor demektir. [VS Code'un macOS komut satırı rehberi](https://code.visualstudio.com/docs/setup/mac#launch-vs-code-from-the-command-line)

Windows ve Linux kullanıcıları da VS Code'un kurulumunda **Add to PATH** seçeneğini etkinleştirmelidir.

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

Her eklentiyi tek tek arayın. **Python**, **Jupyter** ve **WSL** için yayımlayan kişinin **Microsoft** olduğundan emin olun.

1. Arama kutusuna `Python` yazın ve Microsoft'un **Python** eklentisini seçin.

![Python eklentisi arama sonucu](images/kurulum/python-arama.png)

2. Eklenti sayfasındaki **Install** düğmesine tıklayın.

   ![Python eklentisi detay sayfası](images/kurulum/python-eklenti-detay.png)

   **Python eklentisi kurulu olduğu hâlde `Enable (Workspace)` düğmesini görüyorsanız, eklentiyi ders klasörü için etkinleştirmek üzere bu düğmeye tıklayın.** VS Code, güvenilmeyen bir klasörü **Restricted Mode** ile açtığında Python eklentisini devre dışı bırakabilir. Aşağıdaki macOS ekran görüntülerindeki durum diğer işletim sistemlerinde de görülebilir.

   ![Python eklentisinin sayfasında Enable (Workspace) düğmesi ve sol altta Restricted Mode göstergesi](images/kurulum/python-enable-workspace.png)

   Güven onayı açılırsa, **yalnızca açtığınız klasörün kaynağını doğruladıysanız ve dosyaların yazarlarına güveniyorsanız** **Trust Folder & Continue** düğmesine tıklayın. Emin değilseniz **Cancel** seçeneğini kullanın.

   ![VS Code klasör güveni penceresinde Cancel ve Trust Folder & Continue düğmeleri](images/kurulum/python-workspace-trust.png)

3. Aynı işlemi `Jupyter` için tekrarlayın.
4. Windows/WSL kullanıyorsanız `WSL` aratıp Microsoft'un **WSL** eklentisini de kurun.
5. Philipp Kief'in **Material Icon Theme** eklentisini aratıp kurun. **Kurulumdan sonra Material Icon Theme'i elle etkinleştirin.** Eklenti sayfasında **Set File Icon Theme** düğmesine tıklayın. Üstte açılan **Select File Icon Theme** listesinden **Material Icon Theme** satırını seçip `Enter` tuşuna basın.

   ![VS Code'da Set File Icon Theme düğmesi ve üstte açılan listede Material Icon Theme seçeneği](images/kurulum/material-icon-theme-etkinlestirme.png)

   Tema etkinleştiğinde **Explorer** panelindeki dosya ve klasör simgeleri değişir.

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
