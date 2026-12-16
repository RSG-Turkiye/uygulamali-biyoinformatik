# Derse başlamadan önce

Salı günkü ilk derse gelmeden önce aşağıdaki programları bilgisayarınıza kurun. Kurulumları işletim sisteminize uygun videoları izleyerek tamamlayın. Kurulum sırasında sorun yaşarsanız ekran görüntüsüyle birlikte gruba yazabilirsiniz.

## Windows kullanıcıları

- [WSL (Windows Subsystem for Linux) kurulumu](https://youtu.be/4zGD9-YvZ9o)
- [R ve RStudio kurulumu](https://youtu.be/sApzFHZvgx4)
- [Visual Studio Code kurulumu](https://youtu.be/OyQaMg4qm9w)

## macOS kullanıcıları

- [Visual Studio Code kurulumu](https://youtu.be/oQRPV8PYQYA)
- [R ve RStudio kurulumu](https://youtu.be/sApzFHZvgx4) — Videodaki macOS adımlarını izleyin.

### WSL videosu için önemli not

WSL videosunu **Linux dağıtımının kurulumuna kadar** izleyin. Videoda gösterilen sonraki kurulum ve çalışma adımlarını şimdilik uygulamayın.

Videonun yaklaşık 2:53. dakikasında Linux dağıtımı seçmeniz istenir. Listede **Ubuntu 26.04.1 LTS** varsa onu seçin. Bu seçenek yoksa **Ubuntu 24.04.1 LTS** seçin.

Videoda bu aşamada görünen dağıtım listesi aşağıdaki gibidir. Listede Ubuntu 26.04.1 LTS görünmüyorsa Ubuntu 24.04.1 LTS seçeneğini kullanın.

![WSL kurulumunda görünen Linux dağıtımı listesi](GETTING-STARTED-assets/wsl-linux-distribution-list.jpeg)

Ubuntu kurulumu tamamlandıktan sonra Windows'un yerel PowerShell veya Windows Terminal uygulamasını açıp bir kez aşağıdaki komutu çalıştırın:

```powershell
wsl
```

Ubuntu kabuğu açıldığında WSL çalışıyor demektir. Ders komutlarını daha sonra VS Code'a bağlandığınız WSL terminalinde çalıştıracaksınız. VS Code kurulumu sırasında videoda gösterilen ek işlemler olabilir. Şimdilik yalnızca VS Code'un kurulması yeterlidir.

WSL içindeki Ubuntu terminalinde `dnf` komutu önerilirse onu kullanmayın. Ubuntu için doğru güncelleme komutu şudur:

```bash
sudo apt update && sudo apt upgrade -y
```

## AlmaLinux yanlışlıkla kurulduysa

WSL'yi baştan kurmanız gerekmez. AlmaLinux dağıtımını kaldırıp Ubuntu kurabilirsiniz. **`wsl --unregister` komutu seçtiğiniz dağıtımdaki tüm dosyaları siler.** Windows'taki kişisel dosyalarınızı etkilemez. AlmaLinux kurmadıysanız bu bölümü atlayın.

1. Windows Başlat menüsünde **PowerShell** aratın ve **Yönetici olarak çalıştır** seçeneğini açın.
2. Yüklü dağıtımları kontrol edin:

   ```powershell
   wsl -l -v
   ```

3. Listede `AlmaLinux-9` görünüyorsa kaldırın. İsmi farklıysa listede görünen ismi kullanın:

   ```powershell
   wsl --unregister AlmaLinux-9
   ```

4. Kurulabilir dağıtımları listeleyin:

   ```powershell
   wsl --list --online
   ```

5. Listede `Ubuntu-26.04` varsa onu kurun:

   ```powershell
   wsl --install -d Ubuntu-26.04
   ```

   Bu seçenek yoksa Ubuntu 24.04'ü kurun:

   ```powershell
   wsl --install -d Ubuntu-24.04
   ```

6. Ubuntu açıldığında küçük harflerden oluşan, boşluk ve Türkçe karakter içermeyen bir kullanıcı adı oluşturun. Şifrenizi unutmayın. Şifre yazarken ekranda karakter görünmemesi normaldir.
7. Ubuntu terminalinde kurulumu kontrol edin:

   ```bash
   cat /etc/os-release
   ```

   Çıktıda Ubuntu 26.04 LTS veya Ubuntu 24.04 LTS görünüyorsa kurulum tamamlanmıştır.
