"""Where every piece of the candlestick goes. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Candlestick'
from live import Live, control, frame, least, number


from live import Live, control, frame, number


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
STICK = control('Stick height', 'H', .1776, .08, .40); CANDLE = control('Candle length', 'C', .095, .02, .35, tip='All of it, with the part inside the socket'); BURNT = control('Burnt', 'B', .8, 0., 1., 'FACTOR', '0 is a new candle')
SOCKET = .1412 / .1776   # how far up the bottom of the socket is, as a share of the height
MATERIALS = {'brass/Aged brass': ['Aged brass'], 'tallow/Tallow': ['Tallow', 'Wick']}
GROUPS = {'turned-part/Turned part': ['Turned part'], 'candle/Candle': ['Candle']}
OUTLINES = {'turned-part/Turned part': ['Candlestick']}
MOVING = []


def pieces():
    return [dict(name='stick', group='Turned part', set=dict(Outline=('object', 'Candlestick'), Length=STICK, Seed=1, Out_of_round=0., Unevenness=.05, Turning_marks=.25, Knocks=.15, Dirt=.55), mat={'Sides': 'Aged brass', 'Ends': 'Aged brass'}, at=frame(X, Y, (0, 0, 0))),
            dict(name='candle', group='Candle', set=dict(Length=CANDLE, Width=.0207, Burnt=BURNT, Drips=.55, Drip_length=.040, Seed=4), mat={'Tallow': 'Tallow', 'Wick': 'Wick'}, at=frame(X, Y, (0, 0, STICK * SOCKET + .0004)))]
