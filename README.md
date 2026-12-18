# Shubham Kumar Verma - Professional Developer Portfolio

Clean, modern, simple, and high-performance personal developer portfolio for **Shubham Kumar Verma** (Full Stack Web Developer, WordPress Custom Plugin Architect, and Python Django / AI Specialist).

---

## 🎨 Design Philosophy & Color Palette
Powered by the **Unbounded / World Law Alliance (WLA)** enterprise design system:
```css
:root {
  --ub-ink: #061713;       /* Deep Midnight Forest Ink */
  --ub-ink2: #0F2A22;      /* Deep Ink Accent */
  --ub-paper: #FFFFFF;     /* Crisp Pure White Surface */
  --ub-cream: #F4F5EE;     /* Warm Architectural Cream */
  --ub-line: #D9DED0;      /* Subtle Architectural Line */
  --ub-line2: #C9D1B3;     /* Muted Olive Line */
  --ub-text: #13241A;      /* High-Readability Body Text */
  --ub-muted: #5B6659;     /* Secondary Muted Descriptions */
  --ub-olive: #66733F;     /* Signature Olive Accent */
  --ub-sage: #C8D29E;      /* Muted Sage Accent */
  --ub-gold: #C9A227;      /* Warm Gold Highlight */
  --ub-gold2: #A8861B;
  --ub-unione: #2A1A3E;
  --ub-wla: #13241A;
  --ub-unb: #061713;
  --ub-display: 'Inter Tight', Inter, system-ui, sans-serif;
  --ub-body: Inter, system-ui, sans-serif;
  --ub-max: 1440px;
  --ub-gutter: 34px;
}
```
* **Geometry:** **Zero Border Radius (`0px !important`)** across all elements.
* **Layout:** Maximum Width `1440px` (`--ub-max`) & `34px` gutters (`--ub-gutter`).

---

## ⚡ Pure HTML & CSS Features + Global SEO (Zero JS in `index.html`)
* **Zero JavaScript on `view-source:`:** No `<script>` tags and no inline `on*` handlers — 100% pure, semantic HTML5 + CSS3.
* **Pure CSS Light / Midnight Forest Dark Mode:** Checkbox-driven theme switcher in the navbar.
* **Pure CSS Scroll Progress Bar & Mobile Drawer:** Native CSS scroll-timeline progress bar and checkbox off-canvas drawer.
* **Pure CSS Project Category Filters & Architecture Accordions:** Radio-driven filtering for WordPress, Full Stack Web Apps, and Python/AI projects plus native `<details>` highlights.
* **Inline Resume Preview Modal (`:target`) & Inquiry Form:** Zero-JS PDF preview modal and `mailto:` contact inquiry form.
* **Global Technical & Microdata SEO:** Lowercase `index.html`, canonical URL, `hreflang`, Open Graph & Twitter cards, Schema.org Microdata (`ProfilePage`, `Person`, `ItemList`, `FAQPage`), `robots.txt`, `sitemap.xml`, and `manifest.webmanifest`.

---

## 📱 Supported Responsive Breakpoints
1. `1400px` (Ultra-wide desktop)
2. `1300px` (Standard desktop)
3. `1200px` (Small desktop / Laptop)
4. `1100px` (Large tablet landscape)
5. `1080px` (Standard tablet landscape)
6. `980px` (Tablet landscape / Mobile Drawer activate)
7. `880px` (Tablet portrait)
8. `780px` (Small tablet / Large phablet)
9. `680px` (Phablet portrait)
10. `580px` (Standard mobile landscape/portrait)
11. `480px` (Standard smartphone)
12. `360px` (Compact mobile / small screen)

---

## 📁 Clean File Structure
```
├── .github/
│   ├── workflows/ci-cd.yml     # GitHub Actions CI/CD Pipeline (Validation + Artifact Packaging)
│   └── scripts/validate_site.py# Automated HTML, CSS, SEO, JSON-LD & Asset Checker
├── index.html                  # Master Single-Page Developer Portfolio (Pure HTML, JSON-LD + Microdata SEO)
├── 404.html                    # Custom 404 Page
├── netlify.toml                # Netlify Continuous Deployment Config
├── _headers                    # Netlify Security, Cache-Control & X-Robots-Tag Headers
├── robots.txt                  # Search Engine Crawler Directives
├── sitemap.xml                 # XML Sitemap (Pages, Image & Resume PDF)
├── manifest.webmanifest        # Web App Manifest
├── googlec6f1e1e36cfe49f0.html # Google Search Console Ownership Verification
├── README.md                   # Complete Documentation
│
├── CSS/
│   └── Style.css               # Clean White & Emerald Green Stylesheet (Zero Radius, 1400px Max-Width)
│
├── Document/
│   ├── Shubham-Kumar-Verma-Resume.pdf  # Professional Resume PDF (Active Download)
│   └── ShubhamKumarVermaResume (4).pdf
│
├── Image/                      # Profile Photo & Project Screenshots
│   ├── er-shubham-kumar-verma.jpeg # SEO Primary Portrait Photo (1086x1448)
│   ├── shubham.jpeg
│   ├── About.jpg
│   ├── Barain tumor.png
│   ├── e-comerse.png
│   ├── Exele.png
│   ├── LMS.png
│   ├── online qize.png
│   ├── online.jpg
│   ├── SkechArt.png
│   ├── TaskM.png
│   └── TextUtils.png
│
└── Video/
    └── Hero.mp4                # Brand Video Asset
```
