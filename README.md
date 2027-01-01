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

## Right-click a film

In the list Films: Download, Star or unstar (films with a star stay at the top), Use prompt, Use seed, Use all settings, Copy prompt, Continue this film, Join with another film, Upscale x2, Show in folder, Move to Recycle Bin.

## References

Call them ref_1, ref_2 in the scene and in what happens; the film need not begin with them. Several files can be chosen at once.

- **Pictures** (up to 50) of a person, a thing or a place that should look the same.
- **Sounds** (up to 10, 2 to 30 seconds each, 60 together): a voice or a sound to go by. "The baker says with the voice of ref_1: ..."
- **Films** (up to 10, 2 to 30 seconds each, 60 together): who is in it, how they look, move and, with `Hear reference films too`, sound.

Reference pictures and films make every step longer; the estimate counts them. Sounds cost next to nothing.

## Size, frame rate, several at once

Two sizes are 720p. `25 pictures a second` makes movement smoother and has twice the pictures to draw. `Films at once` makes several films from the same
words, each with the next seed; the model is read only once for all, so together they are quicker than one after another. The estimate says when a wish is
larger than any film drawn on this card so far.

## MAGI refiner

Draws a finished film anew at about 1080p with 25 pictures a second; the original and its sound stay. About 2 minutes for 5 seconds of film, 4 for 15.
It draws cleanly only at a few sizes, so the program picks one and gives the film its own shape back. It also puts back the little brightness the refiner takes away, measured against the original.

## Prompt Lab

The second page (Ctrl+2). Write a rough idea and press Enter: a language model on this PC makes the full prompt, in the same three boxes. `Richer`, `Shorter`
and `More cinematic` change it, or change it by hand; `Use in Films` takes it over. Below the pictures you choose what they are for. `The beginning of the film`: the prompt begins from what
is in the picture, and a single picture becomes the first one of the film. `References`: people, things and places (up to 8 pictures here) that the prompt calls ref_1, ref_2; they go to
Films as its references, and `Take from Films` brings them along. `Just talk about it first` is for thinking an idea over; `Write the prompt` then makes the prompt from the talk.
`Add the chosen film` and `Compare the film with the prompt` say what a finished film has missed. The length of the film is the one set on the page Films.

The language model and the films share the graphics card, so they wait for each other: while a film is drawn, the lab waits. The models are listed under
`writers` in `share/settings.json`.

## Files

- `films/`: the finished films, each with a small picture and its settings.
- `data/`: the list of films to be made, with a log for each stage, and the last settings of the window.
- `share/settings.json`: where the model files are. `turn` is a program that waits until the graphics card is free; without it films start at once.
- `src/`: the source. `build.cmd` makes the window, `build-gpu.cmd SOURCE NAME` a program that uses the card, `install.py` puts the window in place. `AIR` is a link to an AIR checkout. `src/tests/drive.py` works the window for tests.
- `engine/`: the programs that draw and refine (AIR, `models/magi2`, each version in a folder of its own), the upscaler (`models/kandinsky6`), ffmpeg.
