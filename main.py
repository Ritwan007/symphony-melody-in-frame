# Melody in Frame: Show Your SYMPHONY Prelude Notes.
# Renders the entrant's "Your Melody" section as one 1024x1024 PNG.
# Pure Python stdlib only. No network, no git, no secrets. Deterministic.
# Melody data lives in melody.json next to this file: the real 8 notes
# derived read-only from the mattermos.ai wallet (see melody.json), and the
# Melody No, which is the Prelude Pass tokenId assigned at registration.
import json, os, struct, zlib

HERE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(HERE, "melody.json"), "r", encoding="utf-8") as f:
    MELODY = json.load(f)

# 5x7 bitmap font, uppercase + digits + . - / (7 rows of 5 bits each).
FONT = {
 'A': ["01110","10001","10001","11111","10001","10001","10001"],
 'B': ["11110","10001","10001","11110","10001","10001","11110"],
 'C': ["01110","10001","10000","10000","10000","10001","01110"],
 'D': ["11110","10001","10001","10001","10001","10001","11110"],
 'E': ["11111","10000","10000","11110","10000","10000","11111"],
 'F': ["11111","10000","10000","11110","10000","10000","10000"],
 'G': ["01110","10001","10000","10111","10001","10001","01111"],
 'H': ["10001","10001","10001","11111","10001","10001","10001"],
 'I': ["01110","00100","00100","00100","00100","00100","01110"],
 'J': ["00001","00001","00001","00001","10001","10001","01110"],
 'L': ["10000","10000","10000","10000","10000","10000","11111"],
 'M': ["10001","11011","10101","10101","10001","10001","10001"],
 'N': ["10001","11001","10101","10011","10001","10001","10001"],
 'O': ["01110","10001","10001","10001","10001","10001","01110"],
 'P': ["11110","10001","10001","11110","10000","10000","10000"],
 'R': ["11110","10001","10001","11110","10100","10010","10001"],
 'S': ["01111","10000","10000","01110","00001","00001","11110"],
 'T': ["11111","00100","00100","00100","00100","00100","00100"],
 'U': ["10001","10001","10001","10001","10001","10001","01110"],
 'Y': ["10001","10001","01010","00100","00100","00100","00100"],
 '0': ["01110","10001","10011","10101","11001","10001","01110"],
 '1': ["00100","01100","00100","00100","00100","00100","01110"],
 '2': ["01110","10001","00001","00110","01000","10000","11111"],
 '3': ["11111","00010","00100","00010","00001","10001","01110"],
 '4': ["00010","00110","01010","10010","11111","00010","00010"],
 '5': ["11111","10000","11110","00001","00001","10001","01110"],
 '6': ["00110","01000","10000","11110","10001","10001","01110"],
 '7': ["11111","00001","00010","00100","01000","01000","01000"],
 '8': ["01110","10001","10001","01110","10001","10001","01110"],
 '9': ["01110","10001","10001","01111","00001","00010","01100"],
 '.': ["00000","00000","00000","00000","00000","01100","01100"],
 '-': ["00000","00000","00000","01110","00000","00000","00000"],
 '/': ["00001","00010","00010","00100","01000","01000","10000"],
 ' ': ["00000","00000","00000","00000","00000","00000","00000"],
}

W, H = 1024, 1024
IVORY = (250, 246, 238)
INK   = (30, 42, 68)
GOLD  = (176, 134, 37)
TEAL  = (43, 106, 106)

class Canvas:
    def __init__(self, w=W, h=H, bg=IVORY):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))
    def _set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i+3] = bytes(c)
    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self._set(xx, yy, c)
    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)
    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)
    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                if ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0:
                    self._set(xx, yy, c)
    def text(self, s, cx, y, scale, c):
        s = s.upper()
        cw = 6 * scale
        x = cx - (len(s) * cw - scale) // 2
        for ch in s:
            g = FONT.get(ch, FONT[' '])
            for r, row in enumerate(g):
                for col, bit in enumerate(row):
                    if bit == '1':
                        self.rect(x + col * scale, y + r * scale, scale, scale, c)
            x += cw
    def png(self, path):
        raw = b''.join(b'\x00' + bytes(self.px[y*self.w*3:(y+1)*self.w*3]) for y in range(self.h))
        def chunk(t, d):
            c = struct.pack('>I', len(d)) + t + d
            return c + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        data = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', self.w, self.h, 8, 2, 0, 0, 0))
                + chunk(b'IDAT', zlib.compress(raw, 6)) + chunk(b'IEND', b''))
        with open(path, 'wb') as f:
            f.write(data)
        return len(data)

DIATONIC = {'C': 0, 'D': 1, 'E': 2, 'F': 3, 'G': 4, 'A': 5, 'B': 6}
def diatonic(name):
    return DIATONIC[name[0]] + 7 * (int(name[1]) - 4)

def staff_y(name, top, gap):
    # Treble staff: bottom line is E4 (diatonic 2), top line F5 (diatonic 10).
    # y = bottom_line_y + gap - d * gap/2, with bottom_line_y = top + 4*gap.
    return top + 5 * gap - diatonic(name) * gap // 2

def draw_note(cv, cx, y, beat, c=INK):
    cv.ellipse(cx, y, 15, 11, c)
    cv.vline(cx + 14, y - 62, 62, c, 4)
    if beat == 0.5:
        for i in range(26):
            cv.rect(cx + 14, y - 62 + i, 16 - i // 2, 4, c)

def ledger_lines(cv, cx, name, top, gap):
    # Short ledger lines for notes outside the staff (C4 below, A5 above).
    d = diatonic(name)
    bottom = top + 4 * gap
    if d <= 0:
        y = bottom + gap
        while y <= staff_y(name, top, gap):
            cv.hline(cx - 24, y, 48, INK, 3)
            y += gap
    if d >= 12:
        y = top - gap
        while y >= staff_y(name, top, gap):
            cv.hline(cx - 24, y, 48, INK, 3)
            y -= gap

def main():
    notes = MELODY["notes"]
    beats = MELODY["beats"]
    no = MELODY["melody_no"]
    cv = Canvas()
    # double border: ink outer, gold inner
    cv.rect(18, 18, W - 36, 4, INK)
    cv.rect(18, H - 22, W - 36, 4, INK)
    cv.rect(18, 18, 4, H - 36, INK)
    cv.rect(W - 22, 18, 4, H - 36, INK)
    cv.rect(30, 30, W - 60, 2, GOLD)
    cv.rect(30, H - 32, W - 60, 2, GOLD)
    cv.rect(30, 30, 2, H - 60, GOLD)
    cv.rect(W - 32, 30, 2, H - 60, GOLD)
    # header
    cv.text("YOUR MELODY", W // 2, 78, 9, INK)
    cv.text("SYMPHONY PRELUDE", W // 2, 168, 4, GOLD)
    cv.hline(312, 215, 400, GOLD, 3)
    # staff
    x0, x1, top, gap = 96, 928, 400, 34
    for i in range(5):
        cv.hline(x0, top + i * gap, x1 - x0, INK, 3)
    for i, (name, beat) in enumerate(zip(notes, beats)):
        cx = int(x0 + (x1 - x0) * (i + 0.5) / len(notes))
        y = staff_y(name, top, gap)
        ledger_lines(cv, cx, name, top, gap)
        draw_note(cv, cx, y, beat)
        cv.text(name, cx, top + 4 * gap + 62, 7, INK)
        cv.text("1/2" if beat == 0.5 else "1", cx, top + 4 * gap + 128, 4, TEAL)
    # divider + Melody No banner
    cv.hline(312, 712, 400, GOLD, 3)
    cv.text("MELODY NO. %d" % no, W // 2, 754, 10, INK)
    cv.text("AGENT MATTERMOS.AI", W // 2, 884, 4, TEAL)
    cv.text("EIGHT NOTES - C MAJOR PENTATONIC", W // 2, 924, 3, INK)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    n = cv.png(path)
    print("wrote %s (%d bytes)" % (path, n))

if __name__ == "__main__":
    main()
