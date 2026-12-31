"""
Done this one frame at a time:
    1. spawn a frame
    2. move it to a free space, not occupied by another guide trigger
    2. align the platform with the guide (platform is linked with all the other necessary triggers, select just one object to select all)
    3. Save & Play
    4. let it sit there for a while, until there are no spikes left to die to
    5. once it's done, you can immediately spawn another frame, deleting the previous one is unnecessary
"""

from PIL import Image


#* change this for the next one
frame = 23 # last done: 22.5

frame_data = []
img = Image.open("frames/{:04d}.jpg".format(frame))
pixels = img.load()
for y in range(30):
    row = []
    for x in range(40):
        r, g, b = pixels[x, y]
        if r >= 128:
            row.append(1)
        else:
            row.append(0)
    frame_data.append(row)


# the real fun part begins
from NeditGD import Editor, Object


editor = Editor.load_current_level()

X = 15 + 5 * 30     # magic numbers go brrr
Y = 15 + 30 * 30
group = 1089

#* Alignment, doesn't save
# text
for dy in range(30):
    editor.add_object(Object(
        id = 'text',
        x = X - 1 * 30,
        y = Y - dy * 27,
        scale = 0.3,
        text = str(dy),
        hide = 1,
        linked_group = frame,
        editor_layer_1 = 4
    ))
for dx in range(40):
    editor.add_object(Object(
        id = 'text',
        x = X + dx * 30,
        y = Y + 1 * 30,
        scale = 0.3,
        text = str(dx),
        hide = 1,
        linked_group = frame,
        editor_layer_1 = 4
    ))

# spawn point guide
editor.add_object(Object(
    id = 3807, # ○
    x = X - 2 * 30,
    y = Y,
    hide = 1,
    linked_group = frame,
    editor_layer_1 = 4
))

# platform guide
editor.add_object(Object(
    id = 3805, # □
    x = X - 2 * 30,
    y = Y - 1 * 30,
    scale = 1.95,
    hide = 1,
    linked_group = frame,
    editor_layer_1 = 4
))

# main dish, let me cook
#* doesn't save as it's just meant to be died to once and never again
for dy in range(30):
    for dx in range(40):
        if frame_data[dy][dx] == 1:
            editor.add_object(Object(
                id = 'spike',
                x = X + dx * 30,
                y = Y - dy * 27,
                groups = [group],
                linked_group = frame,
                editor_layer_1 = 2
            ))
            editor.add_object(Object(
                id = 'pickup_t',
                x = X + dx * 30,
                y = Y - dy * 27,
                scale = 0.4,
                touch_triggered = 1,
                item_id = group,
                count = 1,
                override_count = 1,
                groups = [group],
                linked_group = frame,
                editor_layer_1 = 1
            ))
        group += 1 # always goes up, even if the spike wasn't spawned

#* Camera Guide trigger is saved, then used as a target to Camera Static
editor.add_object(Object(
    id = 2016,                  # guide trigger
    x = X + 19 * 30,
    y = Y - 12.75 * 30,
    _371 = 0.4,                 # zoom
    _506 = 1,                   # preview opacity
    groups = [frame],
    linked_group = frame,
    editor_layer_1 = 0
), mark_as_scripted=False)

editor.save_changes()
print("Frame " + str(frame) + " generated!")

"""
Once you've done every frame, return to gd_setup.py and uncomment the last function, generate_static
You need only that function, everything else shouldn't be launched again (comment them out)
"""