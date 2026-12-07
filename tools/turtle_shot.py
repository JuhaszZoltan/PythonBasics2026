"""A teknőcgrafikás programok képét készíti el a jegyzethez (Linux, képernyő nélkül).
Használat:  xvfb-run -a -s "-screen 0 800x800x24" python3 tools/turtle_shot.py <program.py> <kép.png> [seed] [méret]
A programot változtatás nélkül futtatja: a turtle.done() hívásnál a rajzot elmenti, és kilép.
A bemenetet (input) a szabványos bemenetről kapja. Kell hozzá: python3-tk, xvfb, Pillow (ImageGrab).
"""
import os
import random
import runpy
import sys
import turtle

program, out = sys.argv[1], sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
size = int(sys.argv[4]) if len(sys.argv) > 4 else 600
random.seed(seed)
turtle.setup(size, size, 0, 0)
turtle.tracer(0)
turtle.tracer = lambda *args, **kwargs: None      # a program saját tracer/speed hívása ne lassítson
turtle.Screen().tracer = lambda *args, **kwargs: None


def shot() -> None:
    from PIL import Image, ImageChops, ImageGrab
    turtle.update()
    turtle.getcanvas().update()
    image = ImageGrab.grab(xdisplay=os.environ["DISPLAY"]).convert("RGB")
    image = image.crop((4, 4, size - 4, size - 4))      # a vászon szürke kerete nélkül
    box = ImageChops.difference(image, Image.new("RGB", image.size, image.getpixel((0, 0)))).getbbox()
    if box is not None:                                 # a rajz köré vágjuk, egyforma margóval
        margin = 24
        box = (max(box[0] - margin, 0), max(box[1] - margin, 0),
               min(box[2] + margin, image.width), min(box[3] + margin, image.height))
        image = image.crop(box)
    image.save(out)
    os._exit(0)


turtle.done = shot
turtle.mainloop = shot
turtle.exitonclick = shot
sys.path.insert(0, os.path.dirname(os.path.abspath(program)))
runpy.run_path(program, run_name="__main__")
shot()
