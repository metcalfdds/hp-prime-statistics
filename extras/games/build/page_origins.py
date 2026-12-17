"""page_origins.py -- help page 8 of the bonus games, "Where probability began", with Roger's question of 17 Dec 2026,
07:54, written for a program's prefix (rw, bq, kn).  Its facts: the Pascal-Fermat letters of 1654 on the Chevalier de
Mere's questions (dice, and the problem of points), Cardano's Liber de ludo aleae (written about 1560, printed 1663),
and Gosset's t-test of 1908, published as Student."""


def page(p, n=8, total=8):
    E = 'CHAR(233)'
    L = [
        ('"Just for fun: when you started studying statistics, did you"', 30, 'MAG'),
        ('"think you would be learning about Gosset trying to brew"', 43, 'MAG'),
        ('"better ale, or bettors trying to figure out how to beat the"', 56, 'MAG'),
        ('"house odds?  Analyzing games like this one is where the"', 69, 'MAG'),
        ('"study of probability, and so of statistics, began."', 82, 'MAG'),
        ('"In 1654 a gambler, the Chevalier de M" + %s + "r" + %s + ", brought Blaise"' % (E, E), 100, 'BLK'),
        ('"Pascal questions about dice, and about how to split the"', 113, 'BLK'),
        ('"stakes of a game cut short.  The letters between Pascal and"', 126, 'BLK'),
        ('"Pierre de Fermat that followed are counted as the birth of"', 139, 'BLK'),
        ('"probability.  Gerolamo Cardano had written a book on dice"', 152, 'BLK'),
        ('"and card games a century before; it was printed only in 1663."', 165, 'BLK'),
        ('"And William Gosset, a brewer at Guinness, published the"', 183, 'BLUE'),
        ('"t-test in 1908 under the name Student."', 196, 'BLUE'),
    ]
    out = ['  // ---- %d: where probability began (Roger, 17 Dec 2026, 07:54) ----' % n,
           '  %sPage("%d/%d: Where probability began", %sORNG, #FFF0DCh);' % (p, n, total, p)]
    for s, y, c in L:
        out.append('  %sLn(%s, %d, %s%s);' % (p, s, y, p, c))
    if n == total:
        out.append('  %sPgEnd("%d/%d, tap or key = back to the game");' % (p, n, total))
    else:
        out.append('  hpK := %sPgEnd("%d/%d, tap or key = next page, Esc = back");' % (p, n, total))
        out.append('  IF hpK == 4 THEN RETURN 0; END;')
    return '\n'.join(out) + '\n'


def gosset(p, n=9):
    """help page 9: Roger's story of Gosset at Guinness (17 Dec 2026, 08:11), set to the page's lines"""
    L = [
        ('"Did you ever stop to think why your favorite adult beverage"', 30, 'BLK'),
        ('"tastes the same from month to month, year to year, region"', 43, 'BLK'),
        ('"to region?  Once a brewery settles on a recipe that its"', 56, 'BLK'),
        ('"customers like, it goes to great lengths to turn out the"', 69, 'BLK'),
        ('"same product over and over.  But there are lots of"', 82, 'BLK'),
        ('"variables: where did the water come from, and the barley,"', 95, 'BLK'),
        ('"wheat or rice?  How do the hops taste?"', 108, 'BLK'),
        ('"Those were the problems that Guinness, the famous brewer in"', 126, 'BLUE'),
        ('"Dublin, faced, and it fell to William Gosset to solve them,"', 139, 'BLUE'),
        ('"so that Guinness ale would taste the same over and over."', 152, 'BLUE'),
        ('"But barley trials are costly and slow, so he had only a"', 165, 'BLUE'),
        ('"handful of numbers to work with.  What was he to do?  Why,"', 178, 'MAG'),
        ('"invent some statistics, of course!  His t-test, of 1908, was"', 191, 'MAG'),
        ('"made for small samples like his."', 204, 'MAG'),
    ]
    out = ['  // ---- %d: Gosset and the brewery (Roger, 17 Dec 2026, 08:11) ----' % n,
           '  %sPage("%d/%d: Gosset and the brewery", %sBLUE, %sLBLU);' % (p, n, n, p, p)]
    for s, y, c in L:
        out.append('  %sLn(%s, %d, %s%s);' % (p, s, y, p, c))
    out.append('  %sPgEnd("%d/%d, tap or key = back to the game");' % (p, n, n))
    return '\n'.join(out) + '\n'
