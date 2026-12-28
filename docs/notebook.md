# Notebook

## Test list

Behaviours we know we'll need to test, in order. Take the next one from the top, and add new ones
wherever they belong.

### 2019 day 8 part 2

- An image with no layers can't be decoded, which is reported.
- An image with one layer decodes to that layer.
- A transparent pixel shows the first pixel behind it that isn't transparent.
- A pixel that is transparent in every layer stays transparent.
- Each position in the image is decoded separately.
- Decoding ten times as many layers takes about ten times as long.
- A white pixel is shown as `#` and a black one as a space.
- A pixel that is neither black nor white can't be shown, which is reported.
- Each row of the image is shown on its own line.
- Running day 8 then prints the decoded image.

## Deferred work

Nothing yet.
