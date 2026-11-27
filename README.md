# Rx1 Client

Rx1 Client, **Wurst Client v7.57-MC26.3** tabanlı, görsel ve marka açısından yeniden düzenlenmiş bir Minecraft Fabric modudur.

> **Önemli:** Bu proje, [Wurst Client](https://github.com/Wurst-Imperium/Wurst7) kaynak kodunun değiştirilmiş bir kopyası/fork'udur. Wurst-Imperium ile resmi bir bağlantısı, desteği veya onayı yoktur.

## Sürüm

| Bilgi | Değer |
| --- | --- |
| Rx1 Client | 7.57 |
| Minecraft | 26.3 |
| Mod yükleyici | Fabric |
| Java | 25 |
| Lisans | GPL-3.0 |

## Özellikler

- `net.wurstclient` paketleri `net.rx1client` olarak yeniden adlandırıldı.
- Mod kimliği `rx1`, mod adı ve açıklaması `Rx1 Client` olarak değiştirildi.
- Arayüz renk paleti, simgeler, logo ve taco görselleri yenilendi.
- Eski `wurstclient.net` bağlantıları `rx1client.net` olarak değiştirildi; analitik/güncelleyici bağlantıları erişilemezse sessizce devam eder.
- Kaynak Wurst Client dosyası değiştirilmedi; tüm dönüşümler ayrı bir çalışma kopyasında üretildi.

## Kurulum

1. Minecraft 26.3 için Fabric Loader kurun.
2. Java 25 kullanın.
3. [`Rx1-Client-v7.57-MC26.3.jar`](Rx1-Client-v7.57-MC26.3.jar) dosyasını `mods/` klasörüne kopyalayın.
4. Oyunu Fabric profiliyle başlatın.

## Doğrulama

Yayınlanan jar'ın SHA-256 özeti:

```text
48889b43a7d70faa93757bad8efe6258f232d57a63a8daf970187b3f2bea7e60
```

Kontrol etmek için:

```bash
sha256sum Rx1-Client-v7.57-MC26.3.jar
```

Temiz bir ortamda yeniden üretim de aynı özeti vermiştir.

## Yeniden üretme

`tools/` altındaki betikler orijinal Wurst jar'ını değiştirmeden `build/` içinde çalışır:

```bash
python3 tools/rebrand.py /path/to/Wurst-Client-v7.57-MC26.3.jar
python3 tools/redesign.py
python3 tools/newart.py
python3 tools/package.py
```

`newart.py`, `/usr/share/fonts/noto/NotoSans-Bold.ttf` fontunu kullanır. JAR girdileri sabit zaman damgaları ve sabit sıkıştırma ayarlarıyla paketlenir; bu nedenle aynı girdilerden aynı SHA-256 özeti elde edilir.

## Lisans ve atıf

Orijinal Wurst Client kodu GPL-3.0 lisanslıdır ve **Copyright (c) 2014-2026 Wurst-Imperium and contributors** aittir. Bu fork da aynı lisans koşulları altında sunulur.

- Orijinal proje: <https://github.com/Wurst-Imperium/Wurst7>
- Lisans metni: [`LICENSE`](LICENSE)
- Orijinal lisans dosyası jar içinde `LICENSE-Wurst-Client.txt` olarak korunur.

Bu proje resmi Wurst Client dağıtımı değildir. Kullanım riski ve sorumluluğu kullanıcıya aittir. Dağıtım öncesinde jar bütünlüğü ve yeniden üretim doğrulandı; oyun içi çalışma zamanı testi yapılmadı.
