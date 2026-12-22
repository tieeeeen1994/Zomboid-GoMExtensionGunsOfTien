"""Guns the pass kept, with a gap at the trigger or guard closed: vertices moved in place (raw=True), UVs and texture untouched."""


def front(s, z0, y0, to):
    """Bring the front edge of shell s to y = `to` above z0; vertices ahead of y0 move in proportion."""
    V = s.V.copy()
    for z in set(np.round(V[:, 2], 0)):
        q = (np.abs(V[:, 2] - z) < 2.5) & (V[:, 1] > y0)
        m = np.round(V[:, 2], 0) == z
        if z >= z0 and q.any():
            m &= V[:, 1] > y0
            top = V[q, 1].max()
            s.V[m, 1] += (V[m, 1] - y0) / (top - y0) * (to - top)


def shift(s, dy=0, dz=0, y=(-999, 999), z=(-999, 999)):
    m = (s.V[:, 1] > y[0]) & (s.V[:, 1] < y[1]) & (s.V[:, 2] > z[0]) & (s.V[:, 2] < z[1])
    assert m.any()
    s.V[m, 1] += dy
    s.V[m, 2] += dz


@gun("BIZON", raw=True, nodes="NONE")
def bizon(g):
    front(g.body.shells[1], -34, 66, 95.5)                          # grip head to the guard's rear leg


@gun("BIZON201", raw=True, nodes="NONE")
def bizon201(g):
    front(g.body.shells[2], -34, 66, 95.5)


@gun("AN94", raw=True, nodes="NONE")
def an94(g):
    front(g.body.shells[1], -28, 24, 53.5)


@gun("KEDR", raw=True, nodes="NONE")
def kedr(g):
    shift(g.body.shells[10], dy=4, y=(88, 999))                     # guard's front against the magazine well


@gun("PKM", raw=True, nodes="NONE")
def pkm(g):
    shift(g.body.shells[10], dy=-4, y=(-999, 78))                   # guard's rear leg into the grip


@gun("AC556", raw=True, nodes="NONE")
def ac556(g):
    shift(g.body.shells[4], dy=-3, y=(-999, 113))                   # magazine catch onto the guard


@gun("PPSH41", raw=True, nodes="NONE")
def ppsh41(g):
    shift(g.body.shells[1], dz=1.6, z=(12, 999))                    # stock up to the receiver


@gun("RPK74", raw=True, nodes="NONE")
def rpk74(g):
    shift(g.body.shells[25], dy=3, y=(150, 999))                    # catch block to the magazine
    shift(g.body.shells[24], dy=3, y=(150, 999))
    shift(g.body.shells[2], dz=-4, z=(-999, 23))                    # sling loop's foot into the stock


@gun("A91M", raw=True, nodes="NONE")
def a91m(g):
    shift(g.body.shells[21], dz=-2.4, z=(-999, 50))                 # gas tube down onto the receiver
