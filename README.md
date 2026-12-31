# Bad Apple on Geometry Dash's death markers (unsuccessful)

This idea came by after seeing this specific [Reddit post](https://www.reddit.com/r/geometrydash/s/gVZOuv9Eah). Took me a couple of months before i figured out how to actually make it. Tried SPWN (outdated) and G.js (i get to work with js plenty, no thanks, my GD won't be stained by it), but NeditGD was the one tool i needed that gets its job done

## How it works

<details>
<summary>Since it was written before the catastrophe, let's skip that part</summary>

There is a frame 30 * 40. If the frame is pure white, it all gets covered in spikes (1200 spikes). If it isn't, only the white part is deadly. Dying to those spikes leaves behind a death marker. The frame had to be scaled up on the X axis because of how unpredictably the death markers clustered together even on the slowest of speeds (still cluster on Y, but that's the farthest zoom can go). After respawning, the spike is gone and the player automatically dies to each spike in a frame before it's all covered in death markers in specific places

![That's what i managed to achieve](./src/some_done_frames.png)

Each spike has a Pickup trigger, which tells that the player died to that specific spike. This variable is stored in an ItemID persistent after death. Right after respawning, Item Comp looks at every ItemID and if it's triggered, spawns a Toggle trigger, which removes the spike the player died to along with its Pickup trigger

So the process per spike (there are 1200 at max) can be summarized like this:

1. player dies to a spike
2. persistent ItemID corresponding to that spike goes up
3. player respawns
4. Item Comp checks if ItemID is triggered
5. if it is, toggles the spike, so the player can get to the next one
6. step 1

It's mandatory that the mode is set to Platformer when filling up frames. The automatic change of the player's position is achieved through Move and Pickup triggers. The player is constantly moved forward on a platform, touching Pickup triggers in a row (position on the X axis is stored in ItemID 1 that goes 1-40 and turns 0 upon moving to the next row), but when there are no spikes left in the row, player touches the final Pickup triggers (ItemID 1 turns 0 (X axis), ItemID 2 increases by 1 (Y axis)) and the Spawn trigger then moves the platform to the next line. Both ItemID 1 and 2 are persistent after death, so that upon respawning the platform is moved near the last death.

1. player dies to one of the spikes in a row
2. persistent ItemID 1 (count 1-40, 0 at the end / beginning of the row) stores the X coordinate, ItemID 2 (1-30, 0 only at the first row) - Y
3. Item Comp checks the values of both ItemIDs, so the player gets respawned near the place it last died
4. player gets to the end of the row
5. at the end of it player touches:
    - Pickup (ItemID 1):    the persistent ItemID turns 0 (spawn at the start of the row upon death)
    - Pickup (ItemID 2):    the persistent ItemID goes up (finished the current row, has to be spawned on the next one upon death)
    - Spawn:                player is moved to the next row
6. player is moved to the beginning of the current row first, then moved down to the next row
7. step 1

Be sure to check that the target level is on top of the levels list, Nedit grabs the top one and writes to it. This is what you should see when you launch `gd_setup.py` (level name can be whatever, i just couldn't be bothered to change it):

```
[Nedit]: Reading Unnamed 0
DEBUG: Alignment generated!
DEBUG: Frame generated!
Item Pers generated!
Item Comp generated!
Pickup generated!
Toggle generated!
Move generated!
Row end generated!
Platform generated!
[Nedit]: Added 4 objects to editor.
        ^ Watermark
[Nedit]: Added 6300 objects total.
[Nedit]: Changes saved!
```

![How the initial trigger setup looks like ](./src/initial_setup.png)

I've left some useful notes in each of the files, go check them out!
</details>

## Why that was a bad idea

I hit a hard limit of death markers on frame 23, no more were being generated, no matter what I tried.

![Death markers stop appearing](./src/death_marker_stop.gif)

I couldn't continue this project. Despite this much research and coding, the project couldn't be compiled into one cool continuous level. Yes, i could've done screenshots of individual frames, reset the death markers and generate them for the new ones, but where's fun in that?

## Why this repository exists

It contains useful info on Nedit and GD's levels internal structure, might reuse a couple of tricks from here in future (I hope more successful) projects

## Acknowledgements

- [NeditGD](https://github.com/Boris-Filin/NeditGD) - easy to use Python library for adding objects to GD levels, which doesn't seem to have a proper  documentation (especially for ObjectId and PropertyID aliases)...
- [GD Docs](https://boomlings.dev/) - awesome technical info on how some in-game stuff works. Used these pages:
    - [Client Level String Resource](https://boomlings.dev/resources/client/level-components/level-string) - PropertyIDs, their type and description
    - [Level encoding/decoding](https://boomlings.dev/topics/levelstring_encoding_decoding) - for a function used in `decode_gdlvl.py`