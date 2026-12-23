"""Shapes of gravestones for the cemeteries: outlines for the `plate` part of the recipe stacked_shapes, and a part list with a frame.

Outlines are metres to the right and up from the middle of the foot, as one faces the stone. No names or inscriptions are ever drawn."""
from math import atan2, cos, degrees, hypot, pi, radians, sin



def arch(wide, high, rise=None, n=8, shoulder=0.0):
    """A stone with a rounded head: `rise` is the height of the curve (a half circle if None), `shoulder` a straight step beside it."""
    r = wide / 2 - shoulder
    rise = r if rise is None else rise
    pts = [(-wide / 2, 0), (wide / 2, 0)]
    if shoulder:
        pts += [(wide / 2, high - rise)]
    pts += [(r * cos(pi * k / n), high - rise + rise * sin(pi * k / n)) for k in range(n + 1)]
    if shoulder:
        pts += [(-wide / 2, high - rise)]
    return [[round(x, 3), round(y, 3)] for x, y in pts]


def oval(wide, high, n=16):
    return [[round(wide / 2 * sin(2 * pi * k / n), 3), round(high / 2 * (1 - cos(2 * pi * k / n)), 3)] for k in range(n)]


def ring(wide, high, thick, n=10):
    """An open ring in one outline: out along the rim, back along the inside, with a hair's breadth between its ends at the foot."""
    turn = [2 * pi * (k + .01) / (n + .02) for k in range(n + 1)]
    rim = [(wide / 2 * sin(a), high / 2 * (1 - cos(a))) for a in turn]
    hole = [((wide / 2 - thick) * sin(a), high / 2 - (high / 2 - thick) * cos(a)) for a in reversed(turn)]
    return [[round(x, 4), round(y, 4)] for x, y in rim + hole]


def taper(low, top, high, head=0.0):
    """A shaft narrowing upwards; `head` is the height of its pointed top."""
    pts = [(-low / 2, 0), (low / 2, 0), (top / 2, high - head)] + ([(0, high)] if head else []) + [(-top / 2, high - head)]
    return [[round(x, 3), round(y, 3)] for x, y in pts]


def cross(high, span, arm=.66, thick=.12, flare=0.0):
    """A Latin cross in one piece; `arm` is the height of the crossbar as a share, `flare` widens the ends of the arms."""
    t, s, y, f = thick / 2, span / 2, high * arm, flare
    pts = [(-t, 0), (t, 0), (t, y - t), (s, y - t - f), (s, y + t + f), (t, y + t), (t + f, high), (-t - f, high), (-t, y + t), (-s, y + t + f), (-s, y - t - f), (-t, y - t)]
    return [[round(a, 3), round(b, 3)] for a, b in pts]


class Yard(list):
    """Parts in metres east and north of one point. A place `spot` is (east, north, bearing): the bearing is where the stone's back points,
    so that one who stands before it looks that way."""

    def at(self, spot, right=0.0, deep=0.0):
        a = radians(spot[2])
        return [round(spot[0] + right * cos(a) + deep * sin(a), 3), round(spot[1] - right * sin(a) + deep * cos(a), 3)]

    def box(self, spot, right, deep, wide, thick, low, high, color, **more):
        self.append(dict(shape="box", at_m=self.at(spot, right, deep), size_m=[round(wide, 3), round(thick, 3)], from_m=round(low, 3), to_m=round(high, 3), turn_deg=round(spot[2], 1), color=color, **more))

    def block(self, spot, right, deep, wide, thick, low, high, color, top=None):
        """A box without an underside, for what stands on something; `top` is the size of its upper face if it tapers."""
        self.append(dict(shape="block", at_m=self.at(spot, right, deep), size_m=[round(wide, 3), round(thick, 3)], from_m=round(low, 3), to_m=round(high, 3), turn_deg=round(spot[2], 1), color=color,
                         **(dict(top_m=[round(v, 3) for v in top]) if top else {})))

    def plate(self, spot, right, deep, outline, thick, low, color, lean=0.0, turn=0.0):
        self.append(dict(shape="plate", at_m=self.at(spot, right, deep), outline=outline, thick_m=round(thick, 3), from_m=round(low, 3), turn_deg=round(spot[2] + turn, 1), lean_deg=round(lean, 1), color=color))

    def drum(self, spot, right, deep, r0, r1, low, high, color, sides=8, turn=0.0):
        self.append(dict(shape="cylinder", at_m=self.at(spot, right, deep), radius_m=round(r0, 3), top_radius_m=round(r1, 3), from_m=round(low, 3), to_m=round(high, 3), sides=sides, turn_deg=round(spot[2] + turn, 1), color=color))

    def ball(self, spot, right, deep, wide, thick, low, high, color):
        self.append(dict(shape="sphere", at_m=self.at(spot, right, deep), size_m=[wide, thick], from_m=round(low, 3), to_m=round(high, 3), color=color))

    def bar(self, spot, a, b, wide, high, color):
        """A rail between two points given as (right, deep, up)."""
        self.append(dict(shape="beam", start=[*self.at(spot, *a[:2]), round(a[2], 3)], end=[*self.at(spot, *b[:2]), round(b[2], 3)], size_m=[wide, high], color=color))


def bearing(a, b):
    """The compass bearing from one point (east, north) to another, and the distance."""
    return degrees(atan2(b[0] - a[0], b[1] - a[1])), hypot(b[0] - a[0], b[1] - a[1])
