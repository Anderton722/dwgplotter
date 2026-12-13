# DWG Plotter outreach: ready-to-submit text (user submits, under their own accounts)
Nothing here has been posted. Check each project's CONTRIBUTING rules and current format before submitting.

## 1. Pull request to mlightcad/awesome-cad
Section: "Web-Based CAD / DXF Viewers" (match the list's existing line format and alphabetical order).

Line to add:
```
- [DWG Plotter](https://github.com/Anderton722/dwgplotter) - Free, open-source (GPL-3.0) DWG/DXF viewer and DWG-to-PDF converter that runs entirely in the browser via LibreDWG compiled to WebAssembly; files are never uploaded. [Live](https://dwgplotter.com/)
```
PR title:
```
Add DWG Plotter (browser-based DWG/DXF viewer and PDF plotter)
```
PR body:
```
Adds DWG Plotter to Web-Based CAD / DXF Viewers.

- Open source: GPL-3.0, https://github.com/Anderton722/dwgplotter
- Reads DWG (R14 to 2018+) with LibreDWG compiled to WebAssembly, and DXF
- Runs fully client-side: drawings are never uploaded
- Plots layouts at their real sheet size with lineweights to vector PDF; PNG/JPG export; layers and a measure tool
- Live demo with a sample drawing: https://dwgplotter.com/?sample

I'm the author.
```

## 2. Pull request / submission to Awesome-AECO
Category: CAD (tag DWG / DXF, open source, web).

Line to add:
```
- [DWG Plotter](https://dwgplotter.com/) - Open-source in-browser DWG and DXF viewer that plots layouts to vector PDF without uploading files. GPL-3.0. ([source](https://github.com/Anderton722/dwgplotter))
```
PR title:
```
Add DWG Plotter to CAD
```
PR body:
```
DWG Plotter is a free, open-source (GPL-3.0) web app for viewing DWG/DXF drawings and plotting them to PDF. It runs entirely in the browser (LibreDWG + WebAssembly), so drawings stay on the user's machine — useful for AEC teams handling drawings under NDA.

Source: https://github.com/Anderton722/dwgplotter
Demo: https://dwgplotter.com/?sample

I'm the author.
```

## 3. SaaSHub listing
- Name: DWG Plotter
- URL: https://dwgplotter.com/
- Tagline (≤60 chars): `Free DWG/DXF viewer and PDF converter in your browser`
- Description:
```
DWG Plotter opens DWG and DXF drawings in the browser and saves them as vector PDF, PNG or JPG. There is no install, no account and no upload: the drawing is read on your own device by LibreDWG compiled to WebAssembly. Each layout plots at its real sheet size with lineweights, in black and white or colour. It also has layer on/off, a snapping measure tool and a DWG version checker. Free and open source (GPL v3).
```
- Categories: CAD, File Converters, PDF Tools
- Alternatives to name: DWG TrueView, eDrawings Viewer, ShareCAD, LibreCAD
- Pricing: Free; Open source: yes; Platforms: Web (Windows, Mac, Linux, ChromeOS)

## 4. AlternativeTo listing
- Name: DWG Plotter
- Website: https://dwgplotter.com/
- Short description (one sentence): `Free, open-source web app that opens DWG and DXF drawings and plots them to PDF without uploading them.`
- Long description: same as the SaaSHub description above.
- License: Free, Open Source (GPL-3.0)
- Platforms: Online / Web-based
- Tags: dwg, dxf, cad-viewer, pdf-converter, autocad-file-viewer, privacy-focused, no-registration-required
- List as alternative to: DWG TrueView, eDrawings Viewer, ShareCAD, A360 Viewer
- Screenshot: https://dwgplotter.com/og.png

## 5. Show HN (one post, once)
Title:
```
Show HN: DWG Plotter – open-source DWG viewer and PDF plotter that runs in the browser
```
Text:
```
I built this because opening a single DWG usually means installing a large desktop viewer or uploading the file to someone's server.

DWG Plotter reads DWG with LibreDWG compiled to WebAssembly (in a worker), so the drawing never leaves your machine. It plots each layout at its real sheet size with lineweights to a vector PDF via pdf-lib, and also reads DXF. GPL-3.0.

Demo with a sample drawing (no file needed): https://dwgplotter.com/?sample
Source: https://github.com/Anderton722/dwgplotter

Known gaps: some SHX fonts are substituted, DXF is model-space only, and complex hatches can differ from AutoCAD's output. Feedback on drawings that render wrong is very welcome.
```

## 6. Three more list PRs (prepared 13 Dec; not opened: needs the user's go-ahead)
a) mcuking/Awesome-WebAssembly-Applications, section "Online Productive Tools" (end of section, before "### Machine Learning"):
```
- [[DWG Plotter] Free, open-source (GPL-3.0) DWG/DXF viewer and DWG-to-PDF plotter that runs entirely in the browser: LibreDWG compiled to WebAssembly reads the drawing locally, nothing is uploaded](https://dwgplotter.com/)
```
b) uretgec/awesome-web-online-tools: new "### CAD Viewer" section before "### Crontab", plus Contents line `  - [CAD Viewer](#cad-viewer) (1)`:
```
- [DWG Plotter](https://dwgplotter.com/) - View DWG and DXF drawings in the browser and plot them to vector PDF, PNG or JPG; files are read locally, never uploaded. 🆓 [🔓](https://github.com/Anderton722/dwgplotter)
```
c) diegoleme/awesome-open-source-alternatives: under Design and Photo, new "### [AutoCAD](https://www.autodesk.com/products/autocad)" before Canva, Contents `  - [AutoCAD](#autocad)` after Adobe Photoshop; disclose authorship:
```
- [DWG Plotter](https://github.com/Anderton722/dwgplotter) - Partial replacement: views DWG/DXF and plots layouts to PDF in the browser; no editing.
```
