"""
This is used to set the following:
    - item pers
    - pickup
    - item comp (after death)
    - toggle (remove spike and on death after... death)
    - platform
    - platform's movement spawn
    - camera static (to follow the frames)

Groups (for myself to look up here):
    - spawn:                                    1 (to teleport to), 2
    - platform:                                 2
    - move platform (to spawn it):              3
    - guides (per frame in frame_to_gd.py):     9 - 1088
    - spikes & pickup:                          1089 - 2288
    - toggle:                                   2289 - 3488
    - move (vertical)                           3489 - 3518
    - move (horizontal)                         3519 - 3558
    - row end                                   3559

ItemIDs:
    - 1:            count 1 - 40 per row, 0 at start / end of the row               move the platform horizontally on death
    - 2:            count 1 - 30 which row was completed, 0 only at the 1st row     move the platform vertically on death
    - 1089 - 2288:  either 0 (not touched) or 1 (died to)                           disable spikes with this group upon death
"""

from NeditGD import Editor, Object


#! DEBUG, check frame_to_gd.py
def generate_alignment():
    """DEBUG: Generates stuff useful for frame alignment"""
    X = 15 + 5 * 30
    Y = 15 + 30 * 30

    for dy in range(30):
        editor.add_object(Object(
            id = 'text',
            x = X - 1 * 30, # 1 * 30
            y = Y - dy * 27,
            scale = 0.3,
            text = str(dy),
            hide = 1,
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
            editor_layer_1 = 4
        ))
    
    # spawn point guide
    editor.add_object(Object(
        id = 3807, # ○
        x = X - 2 * 30,
        y = Y,
        hide = 1,
        editor_layer_1 = 4
    ))

    # platform guide
    editor.add_object(Object(
        id = 3805, # □
        x = X - 2 * 30,
        y = Y - 1 * 30,
        scale = 1.95,
        hide = 1,
        editor_layer_1 = 4
    ))

    print("DEBUG: Alignment generated!")

#! DEBUG, check frame_to_gd.py
def generate_frame():
    """DEBUG: Generates a frame with all 1200 spikes"""
    X = 15 + 5 * 30
    Y = 15 + 30 * 30
    group = 1089

    for dy in range(30):
        for dx in range(40):
            editor.add_object(Object(
                id = 'spike',
                x = X + dx * 30,
                y = Y - dy * 27,
                groups = [group],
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
                editor_layer_1 = 1
            ))
            group += 1

    #* Camera Guide, no group yet as it's a test
    editor.add_object(Object(
        id = 2016,                  # guide trigger
        x = X + 19 * 30,
        y = Y - 12.75 * 30,
        _371 = 0.4,                 # zoom
        _506 = 1,                   # preview opacity
        editor_layer_1 = 0
    ))

    print("DEBUG: Frame generated!")

def generate_item_pers():
    """Generates Item Persistence"""
    X = -25 * 30 - 15
    Y = 15 + 16 * 4 * 30
    group = 1089

    for dy in range(30):
        for dx in range(40):
            editor.add_object(Object(
                id = 3641,          # item pers
                x = X + dx * 15,
                y = Y - dy * 15,
                item_id = group,
                set_persistent = 1,
                editor_layer_1 = 0
            ), mark_as_scripted=False)
            group += 1

    # for move
    editor.add_object(Object(
        id = 3641,                  # item pers
        x = X + 42 * 15,
        y = Y,
        item_id = 1,
        set_persistent = 1,
        editor_layer_1 = 3
    ), mark_as_scripted=False)

    editor.add_object(Object(
        id = 3641,                  # item pers
        x = X + 42 * 15,
        y = Y - 30,
        item_id = 2,
        set_persistent = 1,
        editor_layer_1 = 1
    ), mark_as_scripted=False)

    print("Item Pers generated!")

def generate_item_comp():
    """Checks ItemIDs after death"""
    X = -25 * 30 - 15
    Y = 15 + 16 * 3 * 30
    group = 1089

    for dy in range(30):
        for dx in range(40):
            editor.add_object(Object(
                id = 'item_comp_t',
                x = X + dx * 15,
                y = Y - dy * 15,
                item_id = group,
                item_type_1 = 1,
                num_mod = 1,
                num_mod_2 = 1,
                num_op_1 = 3,
                num_op_2 = 3,
                target = group + 30 * 40,
                editor_layer_1 = 0
            ), mark_as_scripted=False)
            group += 1

    print("Item Comp generated!")

def generate_pickup():
    """Generates Pickup triggers which give the coordinates to move the platform to upon respawn"""
    X = 15 + 5 * 30
    Y = 15 + 30 * 30

    # X
    for dx in range(41):
        editor.add_object(Object(
            id = 'pickup_t',
            x = X + dx * 30,
            y = 15 + 17 * 30,
            scale_x = 0.4,
            scale_y = 27,
            touch_triggered = 1,
            extended_collision = 1,
            multi_trigger = 1,
            item_id = 1,
            count = (dx + 1) % 41,
            override_count = 1,
            linked_group = 1,
            editor_layer_1 = 3
        ), mark_as_scripted=False)

    # Y
    for dy in range(30):
        editor.add_object(Object(
            id = 'pickup_t',
            x = 15 + 45 * 30,
            y = Y - dy * 27,
            scale = 0.4,
            touch_triggered = 1,
            multi_trigger = 1,
            item_id = 2,
            count = dy + 1,
            override_count = 1,
            linked_group = 1,
            editor_layer_1 = 1
        ), mark_as_scripted=False)
        
    print("Pickup generated!")

def generate_toggle():
    """Generates Toggle to hide spikes after death"""
    X = -25 * 30 - 15
    Y = 15 + 27 * 30
    group = 1089

    for dy in range(30):
        for dx in range(40):
            editor.add_object(Object(
                id = 'toggle_t',
                x = X + dx * 15,
                y = Y - dy * 15,
                spawn_triggered = 1,
                target = group,
                groups = [group + 30 * 40],
                editor_layer_1 = 0
            ), mark_as_scripted=False)
            group += 1

    print("Toggle generated!")

def generate_move():
    """Generates platform movement to respawn where you left off"""
    X = -25 * 30 - 15
    Y = 15 + 16 * 3 * 30
    group = 1089 + 30 * 40 * 2

    # vertical
    for dy in range(30):
        editor.add_object(Object(
            id = 'item_comp_t',
            x = X + 42 * 15,
            y = Y - dy * 15,
            num_mod = 1,
            num_mod_2 = dy + 1,
            num_op_1 = 3,
            num_op_2 = 3,
            item_id = 2,
            target = group + dy,
            editor_layer_1 = 1
        ), mark_as_scripted=False)

        editor.add_object(Object(
            id = 'move_t',
            x = X + 44 * 15,
            y = Y - dy * 15,
            groups = [group + dy],
            target = 2,
            move_y = -27 * (dy + 1),
            duration = 0,
            spawn_triggered = 1,
            editor_layer_1 = 1
        ), mark_as_scripted=False)

    # horizontal
    for dx in range(40):
        editor.add_object(Object(
            id = 'item_comp_t',
            x = X + dx * 15,
            y = Y - 32 * 15,
            num_mod = 1,
            num_mod_2 = dx + 1,
            num_op_1 = 3,
            num_op_2 = 3,
            item_id = 1,
            target = group + 30 + dx,
            editor_layer_1 = 3
        ), mark_as_scripted=False)

        editor.add_object(Object(
            id = 'move_t',
            x = X + dx * 15,
            y = Y - 34 * 15,
            groups = [group + 30 + dx],
            target = 2,
            move_x = 30 * (dx + 1),
            duration = 0,
            spawn_triggered = 1,
            editor_layer_1 = 3
        ), mark_as_scripted=False)    

    print("Move generated!")

def generate_row_end():
    """Generates the logic that sends you to the next row"""
    X = -25 * 30 - 15
    Y = 15 + 16 * 3 * 30 - 38 * 15
    group = 1089 + 30 * 40 * 2 + 30 + 40 # whoa
    #? someday i'm gonna be executed by the magic number inquisition

    # spawn at the end of the row that spawns the movement
    editor.add_object(Object(
        id = 'spawn_t',
        x = 15 + 45 * 30,
        y = 15 + 17 * 30,
        scale_x = 0.2,
        scale_y = 27,
        target = group,
        spawn_ordered = 1,
        touch_triggered = 1,
        extended_collision = 1,
        multi_trigger = 1,
        linked_group = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # what is being spawned
    # stops the current movement of the platform
    editor.add_object(Object(
        id = 'stop_t',
        x = X,
        y = Y,
        groups = [group],
        target = 3,
        spawn_triggered = 1,
        multi_trigger = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # moves back
    editor.add_object(Object(
        id = 'move_t',
        x = X + 30,
        y = Y,
        groups = [group],
        target = 2,
        move_x = -42 * 30,
        duration = 0,
        spawn_triggered = 1,
        multi_trigger = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # moves down
    editor.add_object(Object(
        id = 'move_t',
        x = X + 30 * 2,
        y = Y,
        groups = [group],
        target = 2,
        move_y = -27,
        duration = 0.1,
        spawn_triggered = 1,
        multi_trigger = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # spawns the platform movement again
    editor.add_object(Object(
        id = 'spawn_t',
        x = X + 30 * 4,
        y = Y,
        groups = [group],
        target = 3,
        spawn_triggered = 1,
        multi_trigger = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    print("Row end generated!")

def generate_platform():
    """Generates a platform and simple movement start"""
    # spawn point
    editor.add_object(Object(
        id = 3802, # ●
        x = 15 + 3 * 30,
        y = 15 + 30 * 30,
        groups = [1, 2],
        linked_group = 1,
        editor_layer_1 = 1
    ), mark_as_scripted=False)

    # platform
    editor.add_object(Object(
        id = 'block',
        x = 15 + 3 * 30,
        y = 15 + 29 * 30,
        groups = [2],
        dont_boost_y = 1,
        extra_sticky = 1,
        linked_group = 1,
        editor_layer_1 = 1
    ), mark_as_scripted=False)

    # moving it forward
    editor.add_object(Object(
        id = 'move_t',
        x = 15,
        y = 15 + 2 * 30,
        groups = [3],
        target = 2,
        move_x = 42 * 30,
        duration = 3,
        spawn_triggered = 1,
        multi_trigger = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # spawn the initial movement
    editor.add_object(Object(
        id = 'spawn_t',
        x = 15,
        y = 15 + 30,
        target = 3,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    # tp to start
    editor.add_object(Object(
        id = 3022, # teleport
        x = 15,
        y = 15,
        target = 1,
        editor_layer_1 = 0
    ), mark_as_scripted=False)

    print("Platform generated!")

#! should be launched when everything is already done (to calculate the speed)
def generate_static():
    """Generates Camera Static to quickly switch between Camera Guides"""
    static = []

if __name__ == '__main__':
    editor = Editor.load_current_level()

    generate_alignment()
    generate_frame()
    generate_item_pers()
    generate_item_comp()
    generate_pickup()
    generate_toggle()
    generate_move()
    generate_row_end()
    generate_platform()
    #! generate_static()

    editor.save_changes()