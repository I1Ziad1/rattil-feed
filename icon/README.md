# Launcher icon provenance

This directory exists so anyone, including a store reviewer, can check where the app's icon comes from.

- `ic_launcher.xml` — the app's own launcher icon, exactly as it ships in the APK at `res/drawable/ic_launcher.xml`. It is a plain Android vector drawable: a square filled `#14532D`, and one white path with `fillType="evenOdd"` made of two circles (outer: centre 54,54 radius 28; inner: centre 63,54 radius 22, which the even-odd rule cuts out).
- `icon-512.png` — the 512x512 PNG used for store listings. It is a raster of that same drawable: the green square and the crescent produced by those two circles.
- `make-icon.py` — the script that renders the PNG from the same numbers, for anyone who wants to reproduce the shape.

The shape was drawn by the developer as two circles. It was not traced, sampled or copied from any photograph, drawing or third-party image, and no image file was used as input. The green `#14532D` is the app's own colour, also used elsewhere in the app.
