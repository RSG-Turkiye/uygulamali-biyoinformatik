# Git ve GitHub kullanım rehberi

Bu kısa rehber, canlı derste göstereceğimiz ödev teslim akışını hatırlatmak içindir. Git’in bütün özelliklerini anlatmaz; şimdilik aşağıdaki temel akış yeterlidir.

## Git, GitHub ve depo nedir?

- **Git**, dosyalardaki değişiklikleri bilgisayarınızda kaydeden sürüm kontrol aracıdır.
- **GitHub**, Git depolarını çevrim içi saklayan ve paylaşan platformdur.
- **Depo (repository)**, projenin dosyaları ile değişiklik geçmişinin birlikte tutulduğu klasördür. Bilgisayarınızdaki kopya **yerel depo**, GitHub’daki kopya **uzak depo**dur.

![Yerel ve uzak depo arasındaki temel akış](images/git-01-yerel-uzak-depo.svg)

## İlk kurulum: Git bilgileri ve ödev deposu

Git’i bir bilgisayarda ilk kez kullanırken commit’lerde görünecek adınızı ve e-postanızı bir kez ayarlayın:

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "GitHub hesabınızda doğruladığınız e-posta"
```

Bu ayarlar **GitHub’a giriş yapmak değildir**. GitHub kimlik doğrulaması ayrı bir konudur; depo oluşturma ve kimlik doğrulama adımlarını derste göstereceğiz. Şifrenizi veya erişim anahtarınızı kimseyle paylaşmayın.

Kişisel ödev deponuzu GitHub’da oluşturduktan sonra, depo sayfasındaki **Code** düğmesinden HTTPS bağlantısını kopyalayın ve bilgisayarınızda uygun klasörde klonlayın:

```bash
git clone https://github.com/KULLANICI-ADINIZ/uygulamali-biyoinformatik-odevleri.git
cd uygulamali-biyoinformatik-odevleri
```

Klonlama, uzak deponun yerel bir kopyasını ve Git bağlantısını oluşturur. Kişisel deponuzun başlangıç dosyaları ders README’sinde açıklanan yapıyla aynı olmalıdır; dosya adlarını değiştirmeyin.

Hafta 2 teslim README'si için kaynak ödev klasöründeki [`README-sablon.md`](README-sablon.md) dosyasını kişisel deponuzdaki `02-Hafta/` klasörüne kopyalayıp `README.md` adıyla kaydedin. Kontrol sonuçlarını ekran görüntüsü yerine terminalden kopyaladığınız metni README içindeki `text` kod bloklarına yapıştırabilirsiniz. Böylece Windows + WSL ve macOS kullanıcıları aynı teslim yöntemini kullanır.

## Terminalde gezinme

![Terminalde temel dizin gezinme komutları](images/git-02-dizin-gezinme.svg)

```bash
pwd                 # bulunduğunuz klasörü gösterir
ls                  # klasör içeriğini listeler
cd klasor-adi       # alt klasöre girer
cd ..               # bir üst klasöre çıkar
cd                  # ev klasörüne gider
```

`tree -L 5` komutu klasör ağacını gösterir; ancak `tree` bilgisayarınızda kurulu olmalıdır. VS Code’u çalışma alanı dosyasıyla açmak için `code uygulamali-biyoinformatik-odevleri.code-workspace` kullanılabilir; `code` komutu da yalnızca VS Code kurulumu ve PATH ayarı mevcutsa çalışır. Bu rehber, Week 1’de kurulan VS Code entegre terminalindeki komutları esas alır.

## Temel Git komutları

| Komut | Ne yapar? |
|---|---|
| `git clone URL` | Uzak depoyu bilgisayara kopyalar |
| `git status` | Değişen ve izlenmeyen dosyaları gösterir |
| `git pull` | Uzak depodaki yeni değişiklikleri yerel depoya alır |
| `git add DOSYA` | Değişikliği bir sonraki commit için hazırlar |
| `git add .` | Mevcut klasördeki uygun değişiklikleri hazırlar; önce `status` ile kontrol edin |
| `git commit -m "Açıklama"` | Hazırlanan değişiklikleri yerel geçmişe kaydeder |
| `git push` | Yerel commit’leri GitHub’daki uzak depoya gönderir |
| `git log --oneline` | Kısa commit geçmişini gösterir |

Dosyayı editörde **kaydetmek**, yalnızca dosyanın bilgisayarınızdaki güncel içeriğini yazar. `git add` seçilecek değişikliği hazırlar, `git commit` bu hazırlığı yerel geçmişe kaydeder, `git push` ise GitHub’a gönderir:

![Kaydetme, stage etme, commit ve push adımları](images/git-03-degisiklikleri-kaydetme.svg)

## Kişisel ödev deposunda beklenen yapı

Hafta 2 için kaynak README’deki yapı şöyledir:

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

Ödev dosyalarını ve veri dosyalarını yeniden adlandırmayın. Yerel kontrol komutları depo kökünden çalıştırılır:

```bash
rsg-check 02-Hafta
```

## Günlük çalışma ve teslim akışı

Her çalışma oturumunda aşağıdaki sırayı izleyin:

```bash
cd uygulamali-biyoinformatik-odevleri
git pull

# Ödev üzerinde çalışın ve dosyayı editörde kaydedin.
rsg-check 02-Hafta
git status
git add 02-Hafta/1_ters_kompliment.py 02-Hafta/README.md
git commit -m "Hafta 2 ödevlerini güncelle"
git push
```

Gerekiyorsa `git add` satırına değiştirdiğiniz diğer dosyaları da ekleyin; örneğin veri dosyaları için kaynak README’deki yolları kullanın. `rsg-check` komutunu çalıştırmak için Week 2 README’de verilen `assessment` paketini kurmuş olmanız gerekir. Push’tan önce `git status` ile yanlış dosya eklenmediğini kontrol edin.

![Ödev kontrolü ve GitHub’a teslim akışı](images/git-04-odev-teslimi.svg)

GitHub’da teslimi doğrulamak için:

1. Kişisel deponuzun sayfasını yenileyin.
2. İlgili dosyanın doğru klasörde ve güncel içerikle göründüğünü kontrol edin.
3. **Commits** bölümünde son commit’in göründüğünü ve zamanının doğru olduğunu kontrol edin.

Bu eğitim deposundaki `.github/workflows/assessment.yml` dosyası, `assessment` paketinin altyapısını test eder; kişisel olarak yeni oluşturduğunuz ödev depolarında bu workflow’un otomatik bulunduğu varsayılmamalıdır. Mevcut workflow:

- `assessment/**`, `.github/workflows/assessment.yml` veya `.gitattributes` kapsamındaki bir **push** ile,
- aynı yolları etkileyen bir **pull request** ile,
- ya da GitHub Actions sayfasındaki **Run workflow** düğmesiyle (`workflow_dispatch`)
  çalışır.

Çalışma Ubuntu, macOS ve Windows üzerinde Python 3.11 kurar; paketi derleyip kurar, altyapı testlerini, `rsg-check` yardım/version kontrollerini ve örnek dış katılımcı dizini kontrolünü çalıştırır. Sonuçları yalnızca bu workflow gerçekten ilgili GitHub deposunda varsa, depo sayfasındaki **Actions** sekmesinden ilgili çalıştırmayı açarak görebilirsiniz. Kişisel ödev kontrolünün esas yolu, ders README’sindeki yerel `rsg-check` komutlarıdır.

## Kısa sorun giderme

| Belirti | İlk kontrol |
|---|---|
| `not a git repository` | Depo kökünde misiniz? `pwd`, `ls` ve `cd` ile yolu kontrol edin. |
| `git push` kimlik doğrulama istiyor veya reddediliyor | GitHub kimlik doğrulamasını ve uzak depo adresini kontrol edin; `git config` ayarları bunun yerine geçmez. |
| `rsg-check: command not found` | Week 2 README’deki `pip install` komutunu uygulayın; doğru Python ortamını kullandığınızı kontrol edin. |
| `Dosya bulunamadı` | Dosya adını, `02-Hafta/` yolunu ve Türkçe karakter/boşluk kullanılmadığını kontrol edin. |
| `git pull` çakışan değişiklik uyarısı veriyor | Önce dosyayı kaydedin ve `git status` çıktısını derste birlikte inceleyin; bu aşamada kendi başınıza karmaşık Git işlemleri uygulamayın. |
| GitHub’da dosya görünmüyor | Commit ve push yapıldığını, ardından doğru kişisel depo sayfasını açtığınızı kontrol edin. |
