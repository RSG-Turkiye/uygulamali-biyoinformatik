# rsg-check

`rsg-check`, ISCB RSG Türkiye Uygulamalı Biyoinformatik dersi ödevlerini yerel olarak kontrol eden pytest tabanlı bir araçtır. Katılımcı yönergeleri Türkçedir.

## Kurulum

Yayımlanmış paketi kurmak için:

```bash
python -m pip install "git+https://github.com/RSG-Turkiye/uygulamali-biyoinformatik.git#subdirectory=assessment"
```

Güncellemek için aynı komutu `--upgrade` ile çalıştırın. Katılımcının beklenen çalışma dizini `01-Hafta/` klasörüdür:

```bash
rsg-check 01-Hafta
rsg-check 01-Hafta ters_kompliment
rsg-check 01-Hafta mutasyon_tanimi
rsg-check 01-Hafta rna_translasyon
rsg-check 01-Hafta gc_orani
```

Araç, `01-Hafta/` içindeki `1_ters_kompliment.py`, `2_mutasyon_tanimi.py`, `3_rna_translasyon.py` ve `4_gc_orani.py` dosyalarını doğrudan yükler; kurs deposunu veya kişisel çözüm deposunu içe aktarmaz. Fonksiyon adları sırasıyla `ters_kompliment`, `mutasyonlari_belirle`, `rna_cevir` ve `gc_orani_hesapla` olarak kullanılmalıdır. Yeni dersler için ödev tanımı ve test modülleri eklenebilir; CLI yapısını değiştirmek gerekmez.

Geliştiriciler `python -m pytest assessment/tests` ile altyapı testlerini çalıştırabilir. GitHub Actions paket derleme, kurulum, testleri ve geçici katılımcı klasörü kontrolünü Ubuntu, macOS ve Windows üzerinde doğrular.

Kamuya açık testler davranışı kontrol eder; tüm hatalı girdileri veya kötü niyetli kodu kapsamaz. Bu araç bir güvenlik sandbox'ı değildir ve katılımcı kodunu yerel süreçte çalıştırır. Paket yayımlanıp GitHub kurulum komutu doğrulanana kadar araç katılımcılara sunulmuş değildir.
