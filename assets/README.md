# Profile artwork

The banner pairs an original AI-generated illustration with a six-second animation rendered locally. The light gathers in the figure’s hand before the blast fractures the concrete. Each fragment follows its own trajectory and rotation. The lettering stays fixed.

`force.webp` loops at 25 frames per second. The profile uses `force.jpg` when the viewer prefers reduced motion. The contribution heading repeats the pyramid silhouette.

The technology strip uses local SVG symbols and Space Grotesk lettering converted to outlines. The desktop version has one row and the mobile version has two. Both work without external fonts, scripts or icon services.

To rebuild both SVGs with Python 3.9 or newer, run these commands from the repository root.

```sh
python3 -m pip install fonttools
python3 scripts/build-stack.py
```

[Space Grotesk](https://github.com/google/fonts/tree/main/ofl/spacegrotesk) is by Florian Karsten. The font and its [SIL Open Font License](fonts/OFL.txt) are in `fonts/`.

The [contribution workflow](../.github/workflows/snake.yml) uses [Platane/snk](https://github.com/Platane/snk) to generate light and dark SVGs on the `output` branch daily. Both respect reduced motion.
