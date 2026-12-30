# MAGI-Air

Films with sound from words and, if wanted, a first picture. Made on this PC by MAGI-2, with the window in the manner of MM-Air. Private: the model's licence does not allow commercial use.

## Using it

1. Start `MAGI-Air.exe`.
2. **First picture** (optional): the film begins with exactly this picture. Eyes that shall be seen open must be open in it.
3. **Scene**: who and what is there, where it is, how it looks. Name everything that can be seen.
4. **What happens**: one line for each moment. The lines are spread evenly over the film. Words in double quotes are spoken.
5. **Generate**. Several films can be ordered; they are made one after another. The window may be closed meanwhile.

`Stop after this step` ends a drawing without losing it, `Go on` takes it up again. On the right: `Download` copies a film to Downloads, `Reuse` loads
everything it was made with, `Continue` starts the next film with its last picture, `Join…` puts a second film behind the first (press it on the first, then
on the second), `Upscale ×2` makes a copy twice as large.

Two films of 15 seconds, joined, are quicker than one of 30. A full caption in MAGI's own form (it begins with `# global_layer`) can be put into the scene box
or opened with `Open text…`; it is used as it is.

## Files

- `films/`: the finished films, each with a small picture and its settings.
- `data/`: the list of films to be made, with a log for each stage, and the last settings of the window.
- `share/settings.json`: where the model files are. `turn` is a program that waits until the graphics card is free; without it films start at once.
- `src/`: the source. `build.cmd`, then `install.py`. `AIR` is a link to an AIR checkout. `src/tests/drive.py` works the window for tests.
- `engine/`: the program that draws (AIR, `models/magi2`), the upscaler (`models/kandinsky6`), ffmpeg.
