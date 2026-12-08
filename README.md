# Scarlett

Scarlett is a friendly handwritten typeface with a bold felt-tip stroke, based on the handwriting of Charlie Scarlett-Smith and digitized by Jab Bonstein. Every letter, number and symbol is traced from one sheet of Charlie's real pen-on-paper handwriting (`sources/handwriting-sheet.png`), with the stroke weight evened out so it reads consistently at any size.

![Sample](documentation/image1.png)

## Character set

Google Fonts **Latin Core**: A–Z, a–z, 0–9, punctuation and symbols, and accented letters for most Western and Central European languages.

## Building

```bash
make build
```

This creates a virtual environment, installs the requirements and builds the fonts into `fonts/` with [gftools builder](https://github.com/googlefonts/gftools). `make test` runs the Google Fonts checks with fontbakery.

`sources/Scarlett.glyphs` is the master source. `tools/` contains the scripts used to trace the original handwriting sheet into it.

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See [OFL.txt](OFL.txt). The license is also available with a FAQ at https://openfontlicense.org
