"""Schedule the included renderer from Blender's desktop Python console."""
import runpy
import sys
from pathlib import Path

import bpy


def render(story, *options):
    runner = Path(__file__).resolve().with_name("render.py")

    def run():
        original_args = sys.argv
        original_path = sys.path[:]
        try:
            sys.modules.pop("studio", None)
            sys.argv = ["Blender", "--", str(Path(story).resolve()), *options]
            runpy.run_path(str(runner), run_name="__main__")
        finally:
            sys.argv = original_args
            sys.path[:] = original_path

    bpy.app.timers.register(run, first_interval=0.1)
