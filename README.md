# Surat Nu Jaman — standalone directory

This folder is independent of the CMS. Upload its contents to your website's public root.

```text
index.html
logo.png                 ← add your logo here
menu/
  shops.json             ← add one entry per restaurant
  shivam/
    index.html           ← copy the generated restaurant website here
    assets/
  sainath/
    index.html
    assets/
```

Open through an HTTP server or web hosting. Double-clicking index.html with a file:// URL will not load JSON reliably. From the CMS server, this directory can be previewed at `/surat-nu-jaman/`.

## Add a shop

Copy the restaurant's published folder into `menu/`. Edit `menu/shops.json` with an array like this (replace with real shop details):

```json
[
  {
    "name": "Shivam",
    "name_gu": "શિવમ",
    "area": "Adajan",
    "description": "Pizza, sandwiches and snacks.",
    "cuisine": ["Pizza", "Sandwich", "Jain options"],
    "keywords": ["pizza", "પિઝા", "sandwich", "સેન્ડવિચ", "fries", "Jain"],
    "image": "menu/shivam/assets/logo.png",
    "url": "menu/shivam/"
  }
]
```

Paths are relative to the homepage. The image is optional; a letter placeholder is shown if omitted or missing. Copy the exact exported image filename (for example logo.jpg instead of logo.png).

Search matches shop names, Gujarati names, areas, cuisines, descriptions and keywords. Add dish names, Gujarati names and common alternate spellings to keywords (e.g. waffle, waffles, woffal, વોફલ). It does not automatically scan restaurant HTML or menu JSON files. Update keywords when dishes change.

Static HTML cannot enumerate server folders automatically. A new shop folder appears in listings only after you add its entry to shops.json. Automatic discovery requires a build script or backend; this standalone version has neither and needs no CMS dependencies. The initial shops.json is empty to avoid broken demo listings.
