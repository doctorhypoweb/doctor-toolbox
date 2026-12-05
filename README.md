# صندوق أدوات د. محمد | Doctor Toolbox

130+ free, privacy-first tools for doctors, content creators and site owners (oncology/medical calculators, writing, social media, SEO and WordPress, images, security, productivity). Everything runs in the browser: no server, no tracking, no upload. Installable as an offline app (PWA).

## Run
Open `index.html`, or `python3 -m http.server`, or `docker build -t tools . && docker run -p 8080:80 tools`.

## Host free
GitHub Pages (workflow included), Netlify (`netlify.toml`), Cloudflare Pages (publish dir `.`).

## Rebuild
Tools are defined in `src/t_*.py`. Run `cd src && ./build.sh`, then copy `site/` here.

## CLI
`python3 cli/medcalc.py bsa 70 175`

## Medical disclaimer
Calculators assist with arithmetic only and do not replace clinical judgment or institutional protocols.
