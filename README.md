# SRD Bricklaying Ltd – website copy

Static copy of https://srdbricklaying.co.uk/ (Home, New Builds, Industrial, House Extensions, Contact), rebuilt as plain HTML and CSS so it can be hosted on GitHub Pages. No build step or dependencies.

## Structure

```
index.html                  Home
get-a-quote/index.html      Block quote calculator
new-builds/index.html
industrial/index.html
house-extensions/index.html
contact/index.html
css/style.css               Shared styles
localise-images.py          Optional: downloads images into assets/
.nojekyll                   Tells GitHub Pages to serve files as-is
```

## Put it on GitHub

1. Create a new repository on GitHub (for example `srd-bricklaying-site`).
2. From this folder:
   ```
   git init
   git add .
   git commit -m "Initial copy of SRD Bricklaying website"
   git branch -M main
   git remote add origin https://github.com/<your-username>/srd-bricklaying-site.git
   git push -u origin main
   ```
3. In the repo, go to **Settings → Pages**, set the source to **Deploy from a branch**, choose `main` and `/ (root)`, and save. The site appears at `https://<your-username>.github.io/srd-bricklaying-site/` after a minute or two.

## Images

Images, the video and the Worksafe PDF currently load directly from the live site at `srdbricklaying.co.uk/wp-content/uploads/`, so they will break if that site is changed or taken down. To make the repo self-contained, run this once on a computer with internet access and commit the result:

```
python3 localise-images.py
git add .
git commit -m "Store images locally"
git push
```

## Notes

- Page text, headings, links, phone numbers, address, hours and service areas match the live site as of 28 November 2026.
- Layout and colours are a close approximation, not a pixel copy of the WordPress/Elementor theme.
- The original site's contact form can't work on GitHub Pages (no server), so the "Get in Touch" form is replaced by an email button. To restore a form, use a service such as Formspree or Web3Forms.
- The Facebook, cookie policy and terms links point to the original destinations.
- If you use a custom domain on GitHub Pages, add a `CNAME` file containing the domain.
