# mini-http

Dış kütüphane (`Flask`, `FastAPI`, `http.server` vb.) kullanmadan, sadece Python standart kütüphanesiyle (`socket` ve `pathlib`) yazılmış basit bir HTTP web sunucusu.

`codecrafters-io/build-your-own-x` içindeki [Let's Build A Web Server](https://ruslanspivak.com/lsbaws-part1/) yaklaşımından ilham alınarak öğrenme amaçlı yapıldı.

## Özellikler

- `127.0.0.1:8080` üzerinde TCP soket bağlantısı dinler ve gelen ham HTTP isteğini terminale yazar.
- İlk satırdaki yolu (`GET /... HTTP/1.1`) ayırarak basit yönlendirme yapar:
  - `/` -> `200 OK`, `public/index.html` dosyasını `text/html; charset=utf-8` olarak döndürür.
  - `/hakkimda` -> `200 OK`, düz metin yanıtı döndürür.
  - Diğer yollar -> `404 Not Found` döndürür.
- Her yanıtta `Content-Type`, `Content-Length` ve `Connection: close` başlıklarını gönderir.

## Çalıştırma

```bash
python server.py
```

Ardından tarayıcıda şu adresleri açabilirsin:

- `http://127.0.0.1:8080/`
- `http://127.0.0.1:8080/hakkimda`
- `http://127.0.0.1:8080/deneme` (404 testi)

Durdurmak için terminalde `Ctrl + C` kullan.
