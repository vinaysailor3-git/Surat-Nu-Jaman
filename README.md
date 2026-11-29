# Surat Nu Jaman

The homepage shows each shop's name and logo. Clicking a shop opens its menu in a new tab.

## GitHub Pages setup (once)

1. Push this repository, including `.github/workflows/pages.yml`, to `main`.
2. In GitHub, open Settings → Pages → Build and deployment → Source and select **GitHub Actions**.
3. Open Actions → Build and deploy shop directory. Run the workflow if the first push has already completed or failed before changing the setting.

## Add a shop

Add and push a folder with this structure:

```text
menu/
  my-new-shop/
    index.html
    assets/
      logo.png
```

Every push to `main` scans all immediate `menu/` folders containing `index.html`, generates the directory, and deploys GitHub Pages. Removing a folder removes its listing on the next deployment. You do not need to edit `shops.json` or the homepage manually.

The shop name comes from its restaurant-logo image alt text, then the HTML title (with a trailing “— Menu” removed), then the folder name. Put the shop's correct name in `<title>Shop Name — Menu</title>`.

Logo files named `logo` with PNG, JPG, JPEG, WebP, SVG, GIF or ICO extensions are detected in `assets/`, `asset/`, or the shop folder. Without a logo, the homepage shows the first letter of the shop name. Search also includes the HTML description and English/Gujarati menu labels.

## Local preview

Run `python scripts/build_directory.py`, then open `_site/index.html` or serve `_site` with a local HTTP server. The build updates both `menu/shops.json` and the embedded fallback in the generated site. `_site` is ignored by Git; source files are left unchanged. Opening the root index directly uses its previously embedded directory.

The homepage brand logo and favicon are stored at `asset/surat nu jaman logo.png`.
