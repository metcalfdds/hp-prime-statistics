def hp_steps(name, zipname='MathLabs_hpprgm.zip', loader='../prime-loader/?labs=1', extra=''):
    return ('<p>The companion program <b>%s</b> runs on the HP Prime and on HP\'s free Virtual Calculator.</p>\n'
            '  <ol class="steps">\n'
            '   <li>Put it on the calculator with the <a href="%s">HP Prime Loader</a>, or copy its file from the <a href="%s" download>zip of calculator files</a>.</li>\n'
            '   <li>On the calculator, press the Home key.</li>\n'
            '   <li>Type <b>%s</b>, with no parentheses after it, and press Enter.</li>\n'
            '  </ol>%s') % (name, loader, zipname, name, extra)

FOOT_OLD = 'from <i>The Statisticles Collection</i>.'
FOOT_NEW = 'from <i>The Statisticles Collection</i>. Page layout revised December 21, 2026.'
POST = [(FOOT_OLD, FOOT_NEW, 1)]


def hp_cipher(name):
    return ('<p>The companion program <b>%s</b> runs on the HP Prime and on HP\'s free Virtual Calculator.</p>\n'
            '  <ol class="steps">\n'
            '   <li>Copy its file from the <a href="CipherLab_hpprgm.zip" download>zip of CipherLab calculator files</a> to the calculator with HP\'s Connectivity Kit.</li>\n'
            '   <li>On the calculator, press the Home key.</li>\n'
            '   <li>Type <b>%s</b>, with no parentheses after it, and press Enter.</li>\n'
            '  </ol>') % (name, name)
