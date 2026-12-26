"""font57.py -- the dot-matrix typeface of RetroRPN: 5 by 7 dots to a letter, drawn for this program on 25 December 2026.

Each letter is seven two-digit hexadecimal numbers, one for each row of dots from the top; the bit 10 is the left dot of five.
`python3 extras/retro/build/font57.py OUT.png` draws the whole typeface."""
F = {
 '0': '0E11111111110E', '1': '040C040404040E', '2': '0E11010204081F', '3': '0E11010601110E', '4': '02060A121F0202', '5': '1F101E0101110E', '6': '0608101E11110E',
 '7': '1F010204080808', '8': '0E11110E11110E', '9': '0E11110F01020C',
 'A': '040A11111F1111', 'B': '1E11111E11111E', 'C': '0E11101010110E', 'D': '1C12111111121C', 'E': '1F10101E10101F', 'F': '1F10101E101010', 'G': '0E11101711110F',
 'H': '1111111F111111', 'I': '0E04040404040E', 'J': '0702020202120C', 'K': '11121418141211', 'L': '1010101010101F', 'M': '111B1515111111', 'N': '11111915131111',
 'O': '0E11111111110E', 'P': '1E11111E101010', 'Q': '0E11111115120D', 'R': '1E11111E141211', 'S': '0F10100E01011E', 'T': '1F040404040404', 'U': '1111111111110E',
 'V': '11111111110A04', 'W': '11111115151B11', 'X': '11110A040A1111', 'Y': '11110A04040404', 'Z': '1F01020408101F',
 'a': '00000E010F110F', 'b': '10101E1111111E', 'c': '00000F1010100F', 'd': '01010F1111110F', 'e': '00000E111F100E', 'f': '0609081C080808', 'g': '000F11110F010E',
 'h': '10101E11111111', 'i': '04000C0404040E', 'j': '0200060202120C', 'k': '10101214181412', 'l': '0C04040404040E', 'm': '00001A15151515', 'n': '00001E11111111',
 'o': '00000E1111110E', 'p': '00001E11111E10', 'q': '00000F11110F01', 'r': '00001719101010', 's': '00000F100E011E', 't': '08081C08080906', 'u': '0000111111130D',
 'v': '00001111110A04', 'w': '00001111151B11', 'x': '0000110A040A11', 'y': '000011110F010E', 'z': '00001F0204081F',
 '+': '0004041F040400', '-': '0000001F000000', '\u2212': '0000001F000000', '=': '00001F001F0000', '*': '0004150E150400', '/': '00010204081000',
 '.': '00000000000C0C', ',': '000000000C0408', ':': '000C0C000C0C00', ';': '000C0C000C0408', '(': '02040808080402', ')': '08040202020408',
 '%': '18190204081303', '!': '04040404000004', '?': '0E110102040004', '^': '040A1100000000', "'": '06040800000000',
 '\u1d07': '1F10101E10101F', '\u03a3': '1F11080408111F', '\u03c7': '00190A04040A13', '\u00b2': '0C120408 1E0000'.replace(' ', ''), '\u21b0': '040C1F0D050101',
}
CHARS = ' ' + ''.join(F)                                   # the space stands first: letter 1 has no dots
BIG = '0123456789-\u2212.,E\u1d07'                         # the letters that a number needs in the large size
ROWS = {k: [int(v[i:i + 2], 16) for i in range(0, 14, 2)] for k, v in F.items()}; ROWS[' '] = [0] * 7
assert all(len(v) == 14 for v in F.values()) and all(c in F for c in BIG)


def runs(ch):
    """the runs of lit dots of a letter: row * 100 + first dot * 10 + length"""
    out = []
    for r, b in enumerate(ROWS[ch]):
        c = 0
        while c < 5:
            if b >> (4 - c) & 1:
                n = 0
                while c + n < 5 and b >> (4 - c - n) & 1: n += 1
                out.append(r * 100 + c * 10 + n); c += n
            else: c += 1
    return out


if __name__ == '__main__':
    import sys
    from PIL import Image, ImageDraw
    W = 20; im = Image.new('RGB', (W * 30 + 10, (len(CHARS) // W + 1) * 45 + 10), '#BAC6A2'); d = ImageDraw.Draw(im)
    for i, k in enumerate(CHARS):
        for n in runs(k):
            for j in range(n % 10):
                x, y = 5 + (i % W) * 30 + (n // 10 % 10 + j) * 5, 5 + (i // W) * 45 + n // 100 * 5; d.rectangle([x, y, x + 3, y + 3], fill='#1F2C1B')
    im.save(sys.argv[1]); print(len(CHARS), 'letters')
