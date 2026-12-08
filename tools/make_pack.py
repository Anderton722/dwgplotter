"""Writes the free sample pack: original DXF drawings made by this script (free to use, CC0), plus a zip of them.
Output: pages/samples/*.dxf and pages/samples/dwgplotter-sample-drawings.zip (build.sh copies pages/samples to dist/samples).
Run: py tools/make_pack.py"""
import math, pathlib, shutil, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'pages' / 'samples'


class DXF:
    def __init__(self, layers):
        self.layers, self.ents = layers, []

    @staticmethod
    def g(*pairs):
        return ''.join(f'{c}\n{v}\n' for c, v in pairs)

    def line(self, lay, x1, y1, x2, y2):
        self.ents.append(self.g((0, 'LINE'), (8, lay), (10, x1), (20, y1), (30, 0), (11, x2), (21, y2), (31, 0)))

    def poly(self, lay, pts, closed=False):
        s = self.g((0, 'LWPOLYLINE'), (8, lay), (90, len(pts)), (70, 1 if closed else 0))
        self.ents.append(s + ''.join(self.g((10, x), (20, y)) for x, y in pts))

    def rect(self, lay, x, y, w, h):
        self.poly(lay, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True)

    def circle(self, lay, cx, cy, r):
        self.ents.append(self.g((0, 'CIRCLE'), (8, lay), (10, cx), (20, cy), (30, 0), (40, r)))

    def arc(self, lay, cx, cy, r, a1, a2):
        self.ents.append(self.g((0, 'ARC'), (8, lay), (10, cx), (20, cy), (30, 0), (40, r), (50, a1), (51, a2)))

    def text(self, lay, x, y, h, s, align=0):
        e = [(0, 'TEXT'), (8, lay), (10, x), (20, y), (30, 0), (40, h), (1, s)]
        if align: e += [(72, align), (11, x), (21, y), (31, 0)]
        self.ents.append(self.g(*e))

    def dim(self, lay, x1, y1, x2, y2, off, h, label=None):  # aligned dimension from lines, ticks and text
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
        a, b = (x1 + nx * off, y1 + ny * off), (x2 + nx * off, y2 + ny * off)
        self.line(lay, x1, y1, *a); self.line(lay, x2, y2, *b); self.line(lay, *a, *b)
        for p in (a, b): self.line(lay, p[0] - h * .4 * (ux + nx), p[1] - h * .4 * (uy + ny), p[0] + h * .4 * (ux + nx), p[1] + h * .4 * (uy + ny))
        self.text(lay, (a[0] + b[0]) / 2 + nx * h * .5, (a[1] + b[1]) / 2 + ny * h * .5, h, label or f'{round(L)}', 1)

    def insert(self, lay, name, x, y, s=1.0):
        self.ents.append(self.g((0, 'INSERT'), (8, lay), (2, name), (10, x), (20, y), (30, 0), (41, s), (42, s), (43, s)))

    def save(self, path, units, ext, blocks=()):
        g = self.g
        hdr = g((0, 'SECTION'), (2, 'HEADER'), (9, '$ACADVER'), (1, 'AC1015'), (9, '$INSUNITS'), (70, units), (9, '$MEASUREMENT'), (70, 1),
                (9, '$EXTMIN'), (10, 0), (20, 0), (30, 0), (9, '$EXTMAX'), (10, ext[0]), (20, ext[1]), (30, 0), (0, 'ENDSEC'))
        lt = g((0, 'TABLE'), (2, 'LTYPE'), (70, 3),
               (0, 'LTYPE'), (2, 'CONTINUOUS'), (70, 0), (3, 'Solid line'), (72, 65), (73, 0), (40, 0.0),
               (0, 'LTYPE'), (2, 'DASHED'), (70, 0), (3, 'Dashed __ __'), (72, 65), (73, 2), (40, 9.0), (49, 6.0), (49, -3.0),
               (0, 'LTYPE'), (2, 'CENTER'), (70, 0), (3, 'Center ____ _ ____'), (72, 65), (73, 4), (40, 20.0), (49, 12.0), (49, -3.0), (49, 2.0), (49, -3.0), (0, 'ENDTAB'))
        la = g((0, 'TABLE'), (2, 'LAYER'), (70, len(self.layers))) + ''.join(
            g((0, 'LAYER'), (2, n), (70, 0), (62, c), (6, l), (370, w)) for n, c, w, l in self.layers) + g((0, 'ENDTAB'))
        blk = g((0, 'SECTION'), (2, 'BLOCKS')) + ''.join(g((0, 'BLOCK'), (8, '0'), (2, b), (70, 0), (10, 0), (20, 0), (30, 0), (3, b), (1, ''), (0, 'ENDBLK'), (8, '0')) for b in blocks) + g((0, 'ENDSEC'))
        body = hdr + g((0, 'SECTION'), (2, 'TABLES')) + lt + la + g((0, 'ENDSEC')) + blk + g((0, 'SECTION'), (2, 'ENTITIES')) + ''.join(self.ents) + g((0, 'ENDSEC'), (0, 'EOF'))
        path.write_text(body, encoding='utf-8', newline='\r\n')
        return path


def flange():  # mechanical part, millimetres, 1:1 on A4
    d = DXF([('0', 7, 25, 'CONTINUOUS'), ('OUTLINE', 7, 50, 'CONTINUOUS'), ('HIDDEN', 8, 25, 'DASHED'), ('CENTRE', 1, 18, 'CENTER'),
             ('DIMS', 3, 18, 'CONTINUOUS'), ('TEXT', 2, 25, 'CONTINUOUS')])
    cx, cy = 80, 110
    d.circle('OUTLINE', cx, cy, 50); d.circle('OUTLINE', cx, cy, 20)
    for k in range(6):
        a = math.radians(k * 60 + 30); d.circle('OUTLINE', cx + 37 * math.cos(a), cy + 37 * math.sin(a), 4.5)
    d.circle('CENTRE', cx, cy, 37); d.line('CENTRE', cx - 58, cy, cx + 58, cy); d.line('CENTRE', cx, cy - 58, cx, cy + 58)
    sx = 170  # side section: plate 12 thick with a 30 mm boss
    d.rect('OUTLINE', sx, cy - 50, 12, 100); d.rect('OUTLINE', sx + 12, cy - 30, 18, 60)
    d.line('HIDDEN', sx, cy - 20, sx + 30, cy - 20); d.line('HIDDEN', sx, cy + 20, sx + 30, cy + 20)
    d.line('CENTRE', sx - 8, cy, sx + 38, cy)
    d.dim('DIMS', cx - 50, cy - 50, cx + 50, cy - 50, -12, 3.5, 'Ø100')
    d.dim('DIMS', sx, cy + 50, sx + 12, cy + 50, 10, 3.5, '12'); d.dim('DIMS', sx, cy - 50, sx + 30, cy - 50, -12, 3.5, '30')
    d.text('TEXT', cx, cy + 62, 3.5, '6 HOLES Ø9 ON PCD 74', 1); d.text('TEXT', cx, cy + 56, 3.5, 'BORE Ø40', 1)
    d.rect('0', 10, 10, 277, 190); d.rect('0', 187, 10, 100, 30)
    d.text('TEXT', 192, 30, 5, 'FLANGE PLATE'); d.text('TEXT', 192, 22, 3, 'Material: S275 steel. Scale 1:1 on A4.'); d.text('TEXT', 192, 15, 3, 'DWG Plotter sample drawing, free to use (CC0).')
    return d.save(OUT / 'flange-plate-mm.dxf', 4, (297, 210))


def site_plan():  # small car park site plan, metres
    d = DXF([('0', 7, 25, 'CONTINUOUS'), ('BOUNDARY', 1, 50, 'DASHED'), ('KERB', 7, 35, 'CONTINUOUS'), ('BAYS', 7, 18, 'CONTINUOUS'),
             ('BUILDING', 7, 70, 'CONTINUOUS'), ('TREES', 3, 18, 'CONTINUOUS'), ('DIMS', 3, 18, 'CONTINUOUS'), ('TEXT', 2, 25, 'CONTINUOUS')])
    d.poly('BOUNDARY', [(0, 0), (60, 0), (60, 40), (0, 40)], True)
    d.rect('BUILDING', 4, 24, 20, 12); d.text('TEXT', 14, 29.5, 1.2, 'OFFICE', 1)
    d.rect('KERB', 28, 4, 28, 32)
    for i in range(11):  # two rows of 2.5 x 5 m bays with a 6 m aisle
        x = 29 + i * 2.5; d.line('BAYS', x, 5, x, 10); d.line('BAYS', x, 30, x, 35)
    d.line('BAYS', 29, 10, 56.5, 10); d.line('BAYS', 29, 30, 56.5, 30)
    d.text('TEXT', 42, 19.5, 1.2, '22 PARKING BAYS 2.5 x 5.0 m', 1)
    d.poly('KERB', [(28, 18), (24, 18)]); d.poly('KERB', [(28, 22), (24, 22)]); d.text('TEXT', 14, 19.4, 1, 'FOOTPATH', 1)
    for x, y in ((6, 6), (12, 8), (18, 5), (8, 14)): d.circle('TREES', x, y, 2)
    d.dim('DIMS', 0, 0, 60, 0, -3, 1, '60.0 m'); d.dim('DIMS', 0, 0, 0, 40, 3, 1, '40.0 m')
    d.circle('TEXT', 55, 45, 2); d.poly('TEXT', [(55, 47.5), (54.3, 43.5), (55.7, 43.5)], True); d.text('TEXT', 55, 48, 1.2, 'N', 1)
    d.text('TEXT', 0, -7, 2, 'SITE PLAN - CAR PARK'); d.text('TEXT', 0, -9.5, 1, 'Units: metres. Scale 1:500. DWG Plotter sample drawing, free to use (CC0).')
    return d.save(OUT / 'car-park-site-plan-m.dxf', 6, (60, 50))


def wiring():  # simple electrical single-line diagram, no units
    d = DXF([('0', 7, 25, 'CONTINUOUS'), ('BUS', 1, 70, 'CONTINUOUS'), ('WIRE', 7, 25, 'CONTINUOUS'), ('DEVICE', 5, 35, 'CONTINUOUS'), ('TEXT', 2, 25, 'CONTINUOUS')])
    d.line('BUS', 20, 150, 220, 150); d.text('TEXT', 20, 155, 4, '400 V MAIN BUSBAR')
    d.line('WIRE', 120, 190, 120, 165); d.rect('DEVICE', 112, 158, 16, 7); d.line('WIRE', 120, 158, 120, 150); d.text('TEXT', 132, 160, 3, 'MAIN SWITCH 100 A')
    for i, (name, amp) in enumerate([('LIGHTING', 16), ('SOCKETS', 32), ('HEATING', 20), ('PUMP', 10), ('SPARE', 16)]):
        x = 40 + i * 40
        d.line('WIRE', x, 150, x, 130); d.rect('DEVICE', x - 5, 118, 10, 12); d.line('DEVICE', x - 5, 118, x + 5, 130)
        d.line('WIRE', x, 118, x, 95); d.circle('DEVICE', x, 90, 5); d.text('TEXT', x, 80, 3, name, 1); d.text('TEXT', x + 7, 122, 2.5, f'MCB {amp} A')
    d.text('TEXT', 20, 60, 5, 'DISTRIBUTION BOARD DB-1 - SINGLE LINE DIAGRAM'); d.text('TEXT', 20, 53, 3, 'Not to scale. DWG Plotter sample drawing, free to use (CC0).')
    return d.save(OUT / 'distribution-board-single-line.dxf', 0, (240, 200))


def xref_site():  # a site layout that shows the house drawing as an xref (an empty block named after the file)
    d = DXF([('0', 7, 25, 'CONTINUOUS'), ('BOUNDARY', 1, 50, 'DASHED'), ('ROAD', 7, 35, 'CONTINUOUS'), ('XREF', 7, 25, 'CONTINUOUS'), ('TEXT', 2, 25, 'CONTINUOUS')])
    d.poly('BOUNDARY', [(2000, 3000), (64000, 3000), (64000, 26000), (2000, 26000)], True)
    d.line('ROAD', 0, 1000, 66000, 1000); d.line('ROAD', 0, -6000, 66000, -6000); d.text('TEXT', 33000, -3200, 600, 'ACCESS ROAD', 1)
    d.insert('XREF', 'house-plan-and-elevation-mm', 0, 0)
    d.text('TEXT', 2000, -9500, 900, 'SITE LAYOUT WITH HOUSE XREF'); d.text('TEXT', 2000, -10900, 400, 'The house is linked from house-plan-and-elevation-mm.dxf. DWG Plotter sample, free to use (CC0).')
    return d.save(OUT / 'site-layout-with-xref.dxf', 4, (66000, 27000), blocks=['house-plan-and-elevation-mm'])


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    files = [flange(), site_plan(), wiring(), xref_site()]
    house = OUT / 'house-plan-and-elevation-mm.dxf'; shutil.copy(ROOT / 'plotter' / 'sample.dxf', house); files.insert(0, house)
    with zipfile.ZipFile(OUT / 'dwgplotter-sample-drawings.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(f, f.name)
        z.writestr('LICENSE.txt', 'These sample drawings were made by DWG Plotter (https://dwgplotter.com/) and are released under CC0 1.0: free to use for any purpose, no attribution needed.\n')
    for f in files: print(f.name, f.stat().st_size // 1024, 'KB')
