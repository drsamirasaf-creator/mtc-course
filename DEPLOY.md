# Deploy the MTC Course Site to GitHub Pages

Run these on your Mac (zsh), ONE command at a time. The repo is already
initialized and committed inside this folder.

## 1. Create the EMPTY GitHub repo first
On github.com, create a new repo named `mtc-course` under `drsamirasaf-creator`.
Do NOT add a README, .gitignore, or license (the folder already has them).

## 2. Point this folder at the repo and push
Extract this bundle, then:

```
cd ~/Downloads/mtc-course
```
```
pwd
```
(confirm you're in the mtc-course folder, then:)
```
git remote add origin https://github.com/drsamirasaf-creator/mtc-course.git
```
```
git branch -M main
```
```
git push -u origin main
```

## 3. Publish the rendered site to GitHub Pages
Quarto builds the site and pushes it to a `gh-pages` branch:
```
quarto publish gh-pages
```
When prompted, confirm the target is `drsamirasaf-creator/mtc-course` and let it
render + publish. The first run creates the `gh-pages` branch and enables Pages.

Your site will be live at:
```
https://drsamirasaf-creator.github.io/mtc-course/
```
(Give GitHub Pages a minute after the first publish.)

## 4. Verify
Open the URL and check:
- The homepage shows the quadruple spine header.
- Chapters 1–7 open with their notebook / workbook / slide links and the green
  validation pill.
- Math renders (MathJax loads from the web — it will NOT render on a machine with
  no internet, but is fine for any normal browser).

## 5. Later: swap the webapp placeholder (after the Lovable domain exists)
macOS `sed` needs the empty-string argument:
```
cd ~/Downloads/mtc-course
```
```
grep -rl "https://PLACEHOLDER" . --include="*.qmd" --include="*.yml" | xargs sed -i '' 's|https://PLACEHOLDER|https://YOUR-REAL-DOMAIN|g'
```
```
quarto render
```
```
quarto publish gh-pages
```
