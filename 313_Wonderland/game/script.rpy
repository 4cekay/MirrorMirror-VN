# Initialization
init python:
    princess_name = "Posh Voice"
    doll_name = "Childish Voice"
    cat_name = "Alley Cat"

    charlie_bad_1 = False
    charlie_bad_2 = False

    # Flash Transition
    flash = Fade(0.1, 0.0, 0.25, color="#fff")
    flash_princess = Fade(0.05, 0.0, 0.25, color="#fffad556")
    flash_teddy = Fade(0.05, 0.0, 0.15, color="#93e8ff56")
    flash_charlie = Fade(0.05, 0.0, 0.15, color="#ff989856")

    # Flashback Fade
    flashback_princess = Fade(0.25, 0.0, 0.5, color="#fffad5ff")
    flashback_charlie = Fade(0.25, 0.0, 0.5, color="#ff9898ff")
    flashback_teddy = Fade(0.25, 0.0, 0.5, color="#93e8ffff")

    # Transition Credits: https://lemmasoft.renai.us/forums/viewtopic.php?t=69087
    eyesopen = ImageDissolve("irismask", 0.25)
    eyesclose = ImageDissolve("irismask", 0.1, reverse=True)

    # Filter Modes
    sepia_mode = False
    princess_mode = False

    # Duplicate Channels for Simultaneous Effects
    renpy.music.register_channel("sound2", mixer="sfx", loop=False)
    renpy.music.register_channel("sound3", mixer="sfx", loop=False)
    renpy.music.register_channel("sound4", mixer="sfx", loop=False)
    renpy.music.register_channel("ambient", mixer="sfx", loop=False)
    renpy.music.register_channel("interface", mixer="sfx", loop=False)

# Narrator Setup
define narrator = Character(None, window_style="narration", what_style="narration_text")

# Player Character Setup
define mc = Character("[player_name]", color="#F3DB61")

# Story Characters Setup
define pr = Character("[princess_name]", color="#EF839E")
define td = Character ("[doll_name]", color="#2EBDFB")
define ch = Character ("[cat_name]", color="#D34444")

# Assets Setup
image shot cat_food = Transform("/beginning_scenes/shot cat_food.png", xsize=1920, ysize=1080)
image shot cat_flashback = Transform("/beginning_scenes/shot cat_flashback.png", xsize=1920, ysize=1080)
image shot cat_chase_flashback = Transform("/beginning_scenes/shot cat_chase_flashback.png", xsize=1920, ysize=1080)
image shot gwen_squeeze_flashback = Transform("/beginning_scenes/shot gwen_squeeze_flashback.png", xsize=1920, ysize=1080)
image shot beginning_transition = Transform("/beginning_scenes/shot beginning_transition.png", xsize=1920, ysize=1080)
image shot beginning_transition_darker = Transform("/beginning_scenes/shot beginning_transition_darker.png", xsize=1920, ysize=1080)
image shot beginning_transition_darkest = Transform("/beginning_scenes/shot beginning_transition_darkest.png", xsize=1920, ysize=1080)
image shot wonderland_transition_flashback = Transform("/beginning_scenes/shot wonderland_transition_flashback.png", xsize=1920, ysize=1080)

image bg street_blurry = Transform("/backgrounds/bg street_blurry.png", xsize=1920, ysize=1080)

image bg blue_wonderland_dark = Transform("/backgrounds/bg blue_wonderland_dark.png", xsize=1920, ysize=1080)
image bg blue_wonderland_twisted_dark = Transform("/backgrounds/bg blue_wonderland_twisted_dark.png", xsize=1920, ysize=1080)
image bg pink_wonderland_dark = Transform("/backgrounds/bg pink_wonderland_dark.png", xsize=1920, ysize=1080)
image bg green_wonderland = Transform("/backgrounds/bg green_wonderland.png", xsize=1920, ysize=1080)
image bg green_wonderland_dark = Transform("/backgrounds/bg green_wonderland_dark.png", xsize=1920, ysize=1080)
image bg green_wonderland_twisted_dark = Transform("/backgrounds/bg green_wonderland_twisted_dark.png", xsize=1920, ysize=1080)

image bg castle_exterior = Transform("/backgrounds/bg castle_exterior.png", xsize=1920, ysize=1080)
image bg castle_exterior_dark = Transform("/backgrounds/bg castle_exterior_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_nomirror = Transform("/backgrounds/bg castle_interior_nomirror.png", xsize=1920, ysize=1080)
image bg castle_interior_nomirror_dark = Transform("/backgrounds/bg castle_interior_nomirror_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror = Transform("/backgrounds/bg castle_interior_coveredmirror.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_dark = Transform("/backgrounds/bg castle_interior_coveredmirror_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_darker = Transform("/backgrounds/bg castle_interior_coveredmirror_darker.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_evendarker = Transform("/backgrounds/bg castle_interior_coveredmirror_evendarker.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_neardarkest = Transform("/backgrounds/bg castle_interior_coveredmirror_neardarkest.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_darkest = Transform("/backgrounds/bg castle_interior_coveredmirror_darkest.png", xsize=1920, ysize=1080)

image mc princess_1 = Transform("/princess_route/mc princess_1.png", xsize=802, ysize=1080)
image princess lipstick = Transform("/princess_route/princess lipstick.png", xsize=1920, ysize=1080)
image princess lipstick_smear = Transform("/princess_route/princess lipstick_smear.png", xsize=1920, ysize=1080)

image teddy crying = Transform("/teddy_route/teddy crying.png", xsize=1920, ysize=1080)
image shot teddy_1 = Transform("/teddy_route/shot teddy_1.png", xsize=1920, ysize=1080)
image shot teddy_2 = Transform("/teddy_route/shot teddy_2.png", xsize=1920, ysize=1080)
image shot teddy_3 = Transform("/teddy_route/shot teddy_3.png", xsize=1920, ysize=1080)
image shot teddy_4 = Transform("/teddy_route/shot teddy_4.png", xsize=1920, ysize=1080)
image shot teddy_4_fading = Transform("/teddy_route/shot teddy_4_fading.png", xsize=1920, ysize=1080)
image shot teddy_4_fading_dark = Transform("/teddy_route/shot teddy_4_fading_dark.png", xsize=1920, ysize=1080)
image shot teddy_4_fading_last = Transform("/teddy_route/shot teddy_4_fading_last.png", xsize=1920, ysize=1080)
image shot teddy_4_blank = Transform("/teddy_route/shot teddy_4_blank.png", xsize=1920, ysize=1080)

image bg blue_wonderland_broken = Transform("/charlie_route/bg blue_wonderland_broken.png", xsize=1920, ysize=1080)
image bg blue_wonderland_broken_dark = Transform("/charlie_route/bg blue_wonderland_broken_dark.png", xsize=1920, ysize=1080)
image charlie grab = Transform("/charlie_route/charlie grab.png", xsize=1920, ysize=1080)
image shot charlie_fade = Transform("/charlie_route/shot charlie_fade.png", xsize=1920, ysize=1080)
image shot charlie_jumpscare = Transform("/charlie_route/shot charlie_jumpscare.png", xsize=1920, ysize=1080)
image shot ending_transition = Transform("/charlie_route/shot ending_transition.png", xsize=1920, ysize=1080)
image shot gwen_asleep = Transform("/charlie_route/shot gwen_asleep.png", xsize=1920, ysize=1080)
image shot gwen_awake = Transform("/charlie_route/shot gwen_awake.png", xsize=1920, ysize=1080)
image bg ending_bedroom = Transform("/charlie_route/bg ending_bedroom.png", xsize=1920, ysize=1080)
image bg ending_bedroom_dark = Transform("/charlie_route/bg ending_bedroom_dark.png", xsize=1920, ysize=1080)
image mc haircut = Transform("/charlie_route/mc haircut.png", xsize=1920, ysize=1080)
image shot cat_food_empty = Transform("/charlie_route/shot cat_food_empty.png", xsize=1920, ysize=1080)
image shot picture = Transform("/charlie_route/shot picture.png", xsize=1920, ysize=1080)
image shot no_picture = Transform("/charlie_route/shot no_picture.png", xsize=1920, ysize=1080)

image bg end_frame_crack = Transform("/ending/bg end_frame_crack.png", xsize=1920, ysize=1080)
image bg end_frame_nocrack = Transform("/ending/bg end_frame_nocrack.png", xsize=1920, ysize=1080)
image ending_screen = Transform("/ending/ending_screen.png", xsize=1920, ysize=1080)

# Filters / Effects
transform sepia_filter:
    matrixcolor (TintMatrix("#a98869") * SaturationMatrix(0.25) if sepia_mode else IdentityMatrix())

transform princess_filter:
    #matrixcolor (TintMatrix("#e5b4ebd2") * SaturationMatrix(0) if princess_mode else IdentityMatrix())
    xanchor 0.5
    xpos 0.50
    yalign 0.5
    zoom 0.6

# Three-Sprite Positioning
transform split_left:
    xanchor 0.5
    xpos 0.20
    yalign 1.0
    zoom 0.9  

transform split_center:
    xanchor 0.5
    xpos 0.50
    yalign 1.0
    zoom 0.9

transform split_right:
    xanchor 0.5
    xpos 0.80
    yalign 1.0
    zoom 0.9

# Sprite Zooms

transform zoom:
    yalign 2
    zoom 1.5

transform zoom_out:
    xpos 0.25
    ypos 0
    zoom 0.5

# Ending Frame Positioning
transform hflip:
    xzoom -1.0

transform ending_text_pos:
    xalign 0.5
    yalign 0.5

# Startup Sequence
label start:
    $ save_name = "???"

    $ player_name = renpy.input("Who are you?", default="Gwen", length=12)
    $ player_name = player_name.strip()

    if not player_name:
        $ player_name = "Gwen"

    "Always a pleasure, [player_name]."
    stop music fadeout 2.0

    "Now…"
    "Rise and shine!"

    window hide Dissolve(.2)

    jump morning_rush_1


    
label morning_rush_1:
    # 1: Morning Rush

    $ save_name = "Ch. 1: Morning Rush"

    play music "/bgm/gwen_theme.mp3" fadein 2.0
    scene bg bedroom 
    with dissolve 
    
    mc "Ughhh…"

    "Your eyes feel even heavier after a night’s sleep."

    mc "(Psh, if you could even call it that…)"

    "Rays of the early morning sun spill through the blinds, starting the day off with its first pesky chore."

    "You bat an arm in the direction of the window, but the comfort of your bed refuses to release you."

    pause 0.5
    $ renpy.music.set_volume(0.1, delay=0.5, channel='music')
    play sound "/morning_rush_1/phone_vibrate.wav" loop volume 0.5
    play sound2 "/morning_rush_1/phone_alarm.wav" loop volume 1.0
    with flash

    mc "(Lord!)"

    play sound3 "/morning_rush_1/blanket_shuffling2.wav"
    
    "Your phone vibrates violently from the edge of the dresser, buzzing without a care as it blares what may just be the worst sound on Earth."

    stop sound3 fadeout 3.0

    mc "One of these days, I’ll change that to something that doesn’t put out my will to live before I get out of bed."

    play sound3 "/morning_rush_1/blanket_shuffling3.wav"

    pause 0.5
    stop sound 
    stop sound2

    mc "What time even is it...?"
    
    show black
    stop sound3
    play sound "/sfx/suspense_reaction.mp3" volume 0.5
    with flash_charlie


    menu: 
        "{w=0.1}6:49"
        "WHAT?":
            $ renpy.music.set_volume(0.75, delay=1.5, channel='music')
            pass

        "I MUST BE HALLUCINATING!":
            $ renpy.music.set_volume(0.75, delay=1.5, channel='music')
            pass
            
        "You take that back...!":
            $ renpy.music.set_volume(0.75, delay=1.5, channel='music')
            pass
    
    play sound "/morning_rush_1/blanket_shuffling1.wav"

    mc "Dammit, I’m gonna be late! I’ll have to go for a simpler look—"
    pause 0.75

    stop sound
    mc "...!"

    pause 0.75

    show shot bedroom_mirror
    $ renpy.music.set_volume(0.01, delay=0.2, channel='music')
    play sound "/morning_rush_1/goofy_suspense_lol.wav" volume 0.25
    with flash

    mc "(I look like a banshee!)"
    
    stop sound fadeout 0.5

    mc "(Why does my face look like it lost a fight?)"
    mc "(Not to mention the rat's nest on my head, ew.)"
    $ renpy.music.set_volume(0.25, delay=1.5, channel='music')

    hide shot
    show black 
    with dissolve

    play sound "/morning_rush_1/rushed_hair_brushing.wav" volume 2.5

    mc "{w=0.35}Cooperate for ONCE…!"

    stop sound fadeout 0.5
    
    play sound "/morning_rush_1/rummaging1.wav" fadein 1.0

    mc "(Where did I put my ID?)"

    menu:
        "{w=0.3}Right, over there!":
            stop sound
            pass

    play sound "/morning_rush_1/rummaging2.wav" volume 0.75 fadein 1.0

    mc "(I swear I left that report on the desk.)"
    menu:
        "Where is it?":
            mc "That was definitely not there yesterday."
            stop sound
            pass

    
    play sound "/morning_rush_1/bag_thud.wav"
    pause 0.5
    play sound2 "/morning_rush_1/bag_zipper.wav"


    menu:
        "That should be everything.": 
            pass

    mc "–Oh!"
    stop music fadeout 1.5
    mc "I almost forgot your breakfast, sorry Char–"

    show shot cat_food
    with dissolve
   
    play music "/bgm/sentimental.wav" volume 1.5 fadein 5.0

    mc "{w=1.0}–lie."
    mc "..."
    mc "Right."

    menu:
        mc "..."
        "...{w=0.75}One less chore, I guess.": 
            stop music fadeout 1.5
            pass

    play sound "/morning_rush_1/deep_breath.wav" volume 2.0
    mc "(Well.)"

    hide shot
    play sound "/morning_rush_1/door_close2.wav"
    scene black
    with flash
    
    mc "(At least I’ll be on time!)"
    $ renpy.music.set_volume(1.0, delay=3.5, channel='music')
    play music "/bgm/daily_life.mp3" fadein 4.0
    play sound2 "/morning_rush_1/running_inside.wav" 

    jump dead_sprint_2

label dead_sprint_2:
    # 2: Dead Sprint

    $ save_name = "Ch. 2: Dead Sprint"

    "You fling yourself out the front door, right past the elevator and sprint down the back stairwell to get out of the building."
    
    stop sound2 fadeout 0.5
    play sound "/dead_sprint_2/running_stairs.wav" volume 0.4

    "Just like yesterday,"
    stop sound fadeout 1.5
    play sound2 "/dead_sprint_2/door_open_close.wav"
    
    "and the day before that."

    play ambient "/ambient/morning_traffic.mp3" loop volume 0.35 fadein 2.0
    scene bg street_blurry with fade

    mc "(You know what they say—)"
    mc "(\"Better to be ugly {i}and{/i} employed, than pretty and {i}jobless.{/i}\")"

    pause 0.5
    play sound "/dead_sprint_2/car_honk1.wav" 
    with flash

    menu: 
        mc "(..!)"
        "Flip him off.":
            mc "YEAH, stick it to the pedestrian who's already running, asshole!"

            play sound "/dead_sprint_2/car_honk2.wav" 
            with flash

            mc "I'M GOING, JEEZ!"
            pass

        "Cross the street faster.":
            mc "Sorry..."
            mc "(This crosswalk has no right being this long at 6 A.M.)"
            pass
            
        "Take your time crossing the street.":
            play sound "/dead_sprint_2/car_honk2.wav" 
            with flash_charlie

            "You whistle as you reach the other side of the street with a petty spring in your step."
            pass


    play sound "/dead_sprint_2/boots_running.wav"
    "You continue in a dead sprint down to the bus stop."

    pause 1.0
    $ renpy.music.set_volume(0.5, delay=0.5, channel='ambient')

    show black
    stop sound 
    play sound "/dead_sprint_2/animal_dash.wav" volume 5.0
    play sound2 "/dead_sprint_2/running_stop.wav"
    $ renpy.music.set_volume(0.4, delay=1.0, channel='music')
    with flash

    mc "GAH–!!"

    "...until a dark little creature zooms past your feet, nearly tripping you over."

    play sound "/dead_sprint_2/meow2.wav" volume 1.5
    mc "Hey! Watch it, little guy…"

    scene shot cat
    with fade

    $ renpy.music.set_volume(0.0, delay=5.0, channel='music')
    "You regain your balance, glancing up in the direction of the creature, and your eyes meet a sight that freezes every bone in your body."
    pause 0.5

    $ renpy.music.set_volume(0.35, delay=0.5, channel='ambient')
    menu:
        "Charlie?": 
            pass
    
    play sound "/dead_sprint_2/meow1.wav" fadein 0.25
    ch "Mrow."

    $ renpy.music.set_volume(0.6, delay=3.0, channel='music')
    mc "Oh, you've {b}really{/b} lost it now, [player_name]..."
    mc "No."
    mc "That's impossible."

    menu:
        mc "You're not..."
        "Slowly approach for a closer look.":
            mc "God, you look just like him when he was a baby..."
            
            "The closer you get to the black-coloured kitten, the more you see your best pal in its stead."
            
            mc "Charlie... {w}\nI've missed you so much, bud."
            mc "I still haven't been able to get rid of your bowl, y'know? {w}\nI hate coming home to see your side of the couch empty."

            "You crouch down slowly, trying your best not to get too choked up and spook the cat."

            mc "Come here, buddy... {w}\nWe can go home..."
            pass

        "Get to work!":
            "You try to shake some sense back into your head, wiping furiously at your eyes."

            mc "...What am I doing?"
            mc "I can't afford to be losing my mind this early on a Wednesday."

            "Taking one last glance at the alley cat, you take a step back, before freezing as its intense gaze meets your own."

            mc "You really are the spitting image of him, though..."
            mc "If it really was you..."

            "Against the better judgement of the past 10 seconds, you step back towards the cat."

            mc "I'd get fired from this crappy job a thousand times. I don't care."
            pass

        "Convince yourself you're just seeing things.":
            "You rub furiously at your eyes, blinking repeatedly up at the morning sky as if it would leave your window to the world squeaky clean."

            mc "I really need to get more sleep; this is insane."

            "You shake your head, running a chilly hand over your face with a defeated chuckle."

            mc "This has gotta be a new low, even for you, [player_name]."
            mc "You see dead people now! {w}\nEr, cats. Dead cats, I guess."
            mc "Hah. {w}\nAs if."
            mc "{w=1.5}...And now, you're talking to yourself!"
            mc "(Let's just get going before this craziness leaks into my work day, god forbid.)"

            pass
    
    play sound "/sfx/cartoon_ding.mp3" volume 0.7
    scene shot cat_chase

    $ renpy.music.set_volume(0.5, delay=0.0, channel='music')
    play sound2 "/dead_sprint_2/meow3.wav" volume 0.4
    with flash
    pause 0.25 

    "Before you can make another move, the cat suddenly perks up and begins to sprint away from you."
    stop music fadeout 0.5
    play sound2 "/dead_sprint_2/animal_scurry.wav" volume 1.5

    play music "/bgm/comedic_sneaky.mp3" fadein 3.0
    menu:
        "CHARLIE!":
            scene black
            with dissolve
            
            mc "WAIT! Come back!"

            play sound2 "/dead_sprint_2/animal_scurry.wav" volume 0.8 fadein 1.5
            "The cat takes off into the dark alleyway, leaving behind a trail of small pawprints."

            pass
        
    jump alley_chase_3

label alley_chase_3: 
    # 3: Alley Chase

    $ save_name = "Ch. 3: Alley Chase"

    "Despite the clock ticking closer to the start of your workday, you feel an inexplicable draw towards the creature currently booking it through the alleyway."
    "Without a second thought,{w}\nyou find yourself unable to do anything but–"

    menu:
        "RUN AFTER HIM!":
            $ renpy.music.set_volume(1.0, delay=1.0, channel='music')

            play sound "/alley_chase_3/running_outside.mp3" volume 1.75 loop 
            $ renpy.music.set_volume(0.5, delay=0.5, channel='ambient')
            "You take off after the cat, abandoning the path to your bus stop and launching into a clumsy pursuit through the dark corridor."
            pass
    
    "The alleyway narrows the further you go in, but like the responsibilities hanging above your head,"
    "the musty, dilapidated surroundings are out of sight, out of mind."
    "Your focus is trained on nothing but the pawprints ahead of you."
    
    mc "Charlie! Stop-"

    stop sound fadeout 0.5
    play sound "/alley_chase_3/stumbling_outside.mp3" volume 1.25 loop 

    $ renpy.music.set_volume(0.65, delay=0.5, channel='music')
    mc "You know I can't do {b}cardio{/b}, Char–!"
    pause 0.65
    stop sound
    play sound "/alley_chase_3/ground_impact.mp3" fadein 0.5
    show shot gwen_fall
    with flash
    mc "WHOA!"

    $ renpy.music.set_volume(0.2, delay=0.5, channel='ambient')
    pause 1.5

    play sound2 "/sfx/cartoon_dizzy_spin.mp3" fadein 0.5
    scene shot gwen_dizzy
    with dissolve

    menu:
        "Ouch.":
            mc "Ugh, that really hurt."
            mc "I knew I shouldn't have worn these boots today..."

            play sound "/alley_chase_3/clothes_wipe.mp3" 
            "You get up slowly, hand pressed firmly against your now-pounding head."

            pass 
    
    scene black
    with dissolve

    mc "...Charlie?"
    
    play sound "/alley_chase_3/dusting_clothing.mp3"

    "You squint back down at the little paw prints, the trail stopping at a wall."

    $ renpy.music.set_volume(0.15, delay=0.3, channel='ambient')
    mc "Damn. A dead en-"

    scene shot tight_alley 
    with dissolve

    $ renpy.music.set_volume(0.05, delay=1.5, channel='music')
    play sound "/sfx/chime_glimmer.mp3" fadein 0.2
    mc "Oh!"
    

    "As you reach the wall, the dim light of the alley reveals a dangerously tight opening that offers little more than darkness at first glance."

    mc "Uh..."

    pause 1.0
    menu:
        "If there's a will, there's a way?":

            scene black with fade
        
            play sound "/morning_rush_1/deep_breath.wav" volume 0.75 fadein 0.2

            "You steel yourself with a shivering inhale, shedding your coat and letting the extra bulk fall onto the ground."
            play sound2 "/alley_chase_3/take_off_jacket.mp3" volume 1.5

            mc "It's only a creepy opening in a dark alley, what could go wrong?"
            mc "(Please don't get stuck...)"
            
            pass
    

    stop music fadeout 2.0
    $ renpy.music.set_volume(1.0, delay=1.0, channel='ambient')

    play ambient "/ambient/dark_alley.mp3" fadein 4.0
    "You begin to squeeze your frame through the gap."
    
    scene shot gwen_squeeze
    play sound "/alley_chase_3/alley_squeeze.mp3" loop 
    with dissolve

    menu:
        "Charlie!":
            mc "Where are you? {w}Please still be there..."
            pass
    
    menu:
        "Go further.":
            mc "Gah!"
            mc "Oh COME ON, where does this even go?"

            show shot gwen_squeeze_darker with dissolve 

            "What little illumination the alley had to offer fades as you shuffle deeper into the gap."

            pass
    

    mc "You're really giving me a tough time here, huh, Charlie?"
    mc "(At least I'm no stranger to things going sideways...)"

    "You continue struggling towards what you hope is the end to this passageway."

    menu: 
        "Almost—!":
            pause 0.75
            menu:
                "...there—!":
                    pass
    
    mc "Hold on, Charlie—!"

    stop sound fadeout 0.5
    play sound2 "/alley_chase_3/alley_shove.mp3"

    pause 0.5

    play sound2 "/alley_chase_3/falling_carpet.mp3" volume 0.75 fadein 0.75
    scene black
    with flash

    "Your knees buckle as you reach the end and force yourself out with all your strength, barely catching yourself against the rough brick wall."

    play sound "/ambient/portal.mp3" volume 0.5 fadein 1.0
    "{w=0.5}Every inhale feels shallow, and you feel your eyelids growing heavy as you struggle to focus your vision once more."

    $ renpy.music.set_volume(0.75, delay=0.5, channel='sound')
    "As you stumble up, you feel the world begin to spin."

    mc "Great. A concussion on top of everyth-"
    
    play sound2 "/sfx/whoosh4.mp3"
    show shot beginning_transition_darkest 
    with dissolve

    "As your eyes finish adjusting, you finally notice the sparks and colours beginning to swirl around you."

    show shot beginning_transition_darker with dissolve

    mc "Huh?"

    play sound3 "/sfx/whoosh1.mp3"
    show shot beginning_transition with dissolve
    "Before you can take another step, the colourful vortex ramps up violently, seemingly sucking you in with no effort."

    menu:
        "HOLD ON-!":
            stop sound fadeout 1.0
            scene shot wonderland_transition
            with flash

            pause 0.5
            play sound "/sfx/whoosh_magic.mp3"
            mc "{w=0.5}AHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH!"
            pause 0.5
            play sound4 "/sfx/whoosh3.mp3"
            pause 0.25 
            
            pass
    
    jump welcome_to_wonderland_4    
    
label welcome_to_wonderland_4:
    # 4: Welcome to Wonderland

    $ save_name = "Ch. 4: Welcome to Wonderland"
    
    scene black 
    with dissolve

    pause 0.5
    stop ambient fadeout 1.0
    play sound "/welcome_to_wonderland_4/fallplop1.mp3"
    with flash

    pause 0.75

    menu:
        "OW!":
            pass
    
    mc "Oughhh..."
    mc "That's gonna leave a mark."

    "While waiting for the pounding in your head to quell, you realize the world has gone quiet."
    "..."
    "{i}Too quiet.{/i}"

    mc "(There's no way it's this quiet outside at 7 A.M. on a weekday.)"

    "As you try to investigate, you realize you've been plopped flat down on the ground."
    "All at once, your senses zone back in, making you very aware of your current, face-down, flat-as-a-pancake position on the ground."

    menu:
        "Get UP, loser!":
            play ambient "/ambient/delirium.mp3" fadein 1.0
            scene bg wonderland_dark with eyesopen
            
            play sound "/welcome_to_wonderland_4/standing_up.mp3" 
            "You scramble up to your feet, dusting yourself off."
            pass
    
    pause 0.75

    stop ambient 
    play sound2 "/sfx/suspense_reaction.mp3" volume 0.5 fadein 0.25
    show black 
    with eyesclose

    mc "{i}Ohmygosh{/i}, this is so embarrassing."
    mc "I really hope nobody saw that. {w}\nNOT my finest moment."

    hide black
    scene bg wonderland_dark 
    with eyesopen
    
    mc "Where even {i}are{/i} you, Charl-"
    
    $ renpy.music.set_volume(1.0, delay=0.5, channel='music')
    play music "/bgm/wonderland_theme.mp3" fadein 3.0
    show bg wonderland with dissolve
    
    pause 3.0
    show bg wonderland with flash
    mc "WHERE THE HELL AM {b}I{/b}?"

    menu: 
        "The alley..?":
            mc "(No...)"
            mc "(Not unless that alleyway was being used as a front by Willy Wonka.){w}\n(Or maybe the Lorax?)"
            mc "(Oh my {i}god{/i}, [player_name]. Does it really matter right now?!)"
            pass

        "I'm getting punked.":
            mc "Someone's gotta be playing a trick on me right now."
            mc "(But who...?)"

            "You start carefully down the path before you, eyes suspiciously narrowed as you examine your surroundings for signs of danger."

            mc "...{w=0.5}Who am I kidding?"
            mc "I have no friends to punk me!"
            
            "You laugh mockingly at yourself."
            "Perhaps a little too loudly—A bird startles out of the trees nearby."
            "Either that, or they couldn't tell if you were laughing or crying and wanted to give you a moment."
            pass

        "I died.":
            mc "{w=1.5}(My god...)"
            mc "(I'm dead... aren't I?)"
            mc "(It's the only reasonable explanation:{w}\nI've died, and gotten REINCARNATED IN A 5-YEAR-OLD'S COLOURING BOOK.)"
            mc "(As PUNISHMENT for a life of mediocrity!)"
            pass
        

    mc "...{w}Did I really just die?"
    play sound "/meeting_teddy_7/walking.wav" volume 0.6 loop

    $ renpy.music.set_volume(0.5, delay=0.5, channel='music')

    "You continue down the road, left with little options outside of marvelling at the mirage of colours making up the world around you."
    mc "Seriously, what {i}is{/i} this place?"

    jump meeting_charlie_5

label meeting_charlie_5:

    $ save_name = "Ch. 5: Meeting Charlie"

    $ cat_name = "???"

    stop music fadeout 1.5
    play sound "/sfx/chime_glimmer.mp3" fadein 0.2
    with flash_charlie

    ch "{i}[player_name!u]{/i}?!"

    play ambient "/ambient/comedy_sneaking.mp3" fadein 0.5 loop
    "You whip around in the voice's direction immediately."
    
    mc "Who's there?!"
    mc "I-I've gotta warn you, you don't wanna mess with me!"
    mc "{w=0.75}(Real convincing, [player_name]. {w=0.35}Now we're really gonna die.)"

    "Nevertheless, you commit to it. What have you got to lose but your life at this point?"
    mc " Don't come closer! I have a yellow belt in Karate!"
    "You get into a flimsy stance, hands ready to chop at any threat."

    "A nearby shuffle clues you in, and you squint as a scraggly cat-like person slowly emerges."

    mc "What the—"

    "You drop the stance, taking a cautious step closer to the cloaked figure."
    
    play sound "/meeting_charlie_5/clothing_rustle.wav" volume 0.6 fadein 1.0
    show charlie shy with dissolve

    $ cat_name = "Cat?"
    ch "What are you doing here, [player_name]?"

    $ cat_name = "Person?"
    ch "How did you even get here?"

    mc "What—"
    mc "Who are you?"
    mc "How do you know my name?"

    "Sensing fear in the creature's eyes, you slowly continue towards it for a closer look."

    mc "Are those ears... real?"
    mc "What even are you?"

    "The creature winces and begins to back off."
    "Its voice is uncharacteristically timid for a black-cloaked figure emerging from the shadows of Candyland."

    $ cat_name = "Cat-Person?"
    ch "We don't have time for all these questions, [player_name]. \nYou can't be here!"
    ch "You have to go back from where you came!"

    mc "...And where is that?"

    show charlie neutral with dissolve
    "You back off from the creature and stomp back to the path, exaggeratedly looking around for a nonexistent exit before hollering back at it."

    mc "As you can SEE, there aren't exactly any emergency exits around here!"
    mc "I sorta just...{w=0.75} fell from the sky!"

    "The cat-person groans and leaves its station to join you on the path."

    show charlie angry
    $ cat_name = "Cat Person"
    ch "You've gotta remember {i}something{/i}.\nPeople don't just end up in a place like this!"

    mc "Well, {i}clearly{/i}, I have!"
    
    show charlie neutral with dissolve
    
    "You can't tell whether you're laughing or crying anymore, either."

    mc "I shouldn't even be here!\nI've definitely missed my bus now, dammit!"

    "With no regard for the cat-like person behind you, you begin staggering down the path as your frustrations boil over."

    ch "W-Wait up!"

    play sound "/meeting_charlie_5/grassy_steps.wav" volume 0.75 fadein 0.5
    "You don't even turn around when you hear another pair of footsteps start following after yours."

    mc "I don't even know if I {i}can{/i} get to work at this rate!"
    
    mc "All I did was follow my cat into an alley—"

    stop ambient fadeout 1.5
    
    ch "{i}[player_name]{/i}..."
    "The creature's voice softens in a way you've heard far too often from the people in your life this year."
    "With pity."

    mc "(Right.)"

    play sound "/meeting_charlie_5/slump_pavement.wav" volume 0.75 fadein 0.5 
    "You slump down onto the ground, right in the middle of the path."

    $ eyesclose = ImageDissolve("irismask", 0.5, reverse=True)
    scene black with eyesclose

    mc "I followed my cat.{w}\nMy {i}dead{/i} cat.{w}\nInto a dark, creepy alleyway!"
    mc "I'm crazy, cat-man!"
    mc "I don't know what I'm doing or why I'm even here!"

    "You bury your face in your hands, trying very hard not to have a total meltdown in the most colourful place on earth."

    play sound "/meeting_charlie_5/soft_steps.wav" volume 0.45 fadein 0.2
    "You hear some soft steps around you, and when you open your eyes..."

    $ eyesopen = ImageDissolve("irismask", 0.75)
    scene bg wonderland_dark with eyesopen
    show charlie neutral_one_hand with dissolve

    "The cloaked creature is crouched down with you, one clawed hand outstretched."

    play music "/bgm/charlie_theme.mp3" fadein 1.5
    ch "Come on, [player_name]."

    "You could almost laugh at how incredulous it all feels as you take the creature's hand."

    mc "How do you even know my name again—?"

    "The creature hesitates, averting its single-eyed gaze away for a second as a thought creeps up on you."

    show shot cat_flashback with flash
    pause 1.5
    show shot cat_chase_flashback with flash
    pause 1.5
    show shot gwen_squeeze_flashback with flash
    pause 1.5
    show shot wonderland_transition_flashback with flash
    pause 1.5 

    scene bg wonderland_dark with dissolve
    show charlie neutral_hood

    menu:
        "Charlie?":
            mc "Could it really be you?"
            pass
    
    $ cat_name = "Charlie?"

    show charlie shy with dissolve
    ch "[player_name]..."

    "You take in the creature's appearance in its entirety for a second."
    "Its posture."
    "Its ears."
    "Those claws."
    mc "(That collar...)"

    mc "{w=1.25}It's really you, isn't it?"
    mc "You're my Charlie."

    $ cat_name = "Charlie"

    show charlie neutral with dissolve

    ch "..."
    ch "[player_name], I know this is a lot to take in."

    mc "Your eye."

    ch "...!"

    mc "You got that scar from a nasty stray, right before we rescued you."

    "A flood of emotion begins to fill you, and your hand trembles in Charlie's clawed, yet soft grip."

    mc "(I can't believe it.)"

    "You finally stand up, not letting go of Charlie's hand."
    "You can barely resist the urge to wrap the scruffy little one before you in the biggest hug; if only it wouldn't risk scaring him away."

    mc "How is this even possible? I feel like I'm dreaming..."
    "Your voice is audibly watery now, but you don't care."

    mc "(Does it even matter right now?)"

    menu:
        "I have Charlie back.":
            mc "I've missed you so much; do you know that?"
            mc "I never thought I'd get to tell you that again."
            
            "Despite the tears now spilling from your eyes, you break into the realest smile you've worn in months."
            pass

    ch "[player_name], I'm so sorry."

    mc "No!"
    mc "No. {w}\nNothing was your fault, buddy, not ever."
    mc "I'm just glad to be here with you again."

    show bg wonderland with dissolve
    "You finally notice the colourful world surrounding you both once more."

    mc "Wherever {i}here{/i} even is, haha."

    "Charlie averts his gaze, looking down at his feet as he gently takes his hand out of your grasp." 
    show charlie neutral_one_hand with dissolve
    "His expression is sombre in a way you've had yet to see."

    ch "That's just the thing."

    stop music fadeout 0.5
    play sound "/sfx/record_scratch.mp3" fadein 0.2
    ch "You can't be here with me, [player_name]."

    pause 0.75
    menu:

        "How could you say that to me?": # pained, grief-absorbed response
            $ charlie_bad_1 = True

            show bg wonderland_dark with dissolve
            
            mc "Don't you know how devastated I was to lose you?"
            mc "I was so lonely, I could barely leave my bed when I woke up and remembered that you were gone!"
            mc "It's like you want to break my heart all over again..."

            ch "[player_name], that's not it, and you know it."
            
            show charlie neutral with flash_charlie
            mc "Do I?!"

            ch "...!"

            mc "I missed you like crazy, Charles."
            mc "I know you missed me too!"
            mc "And now that we're together again, I'm not leaving your side if I can help it!"

            pass

        "I'm already here, though.": # copium response, still some hints of pragmatism
            show bg wonderland_dark with dissolve

            mc "I'm literally right here, Charlie."
            mc "For better or for worse, something led me here."
            mc "And I'm pretty sure that \"something\" was you! "

            show charlie shy with dissolve

            ch "No..."
            ch "I didn't— I mean, that couldn't have been me."
            ch "Even if it somehow was, I'd never intend on leading you to a place like this."

            "You scoff incredulously, gesturing to the world of colour around you."
            
            mc "You mean to a literal fairytale land?"
            mc "There are worse places to be on a Wednesday morning, if you ask me!"

            ch "That's not what I mean."

            "You shake your head, shooting down his negativity."

            mc "I don't know how this all works, or why it happened,"
            mc "but what I {i}do{/i} know, is that I have my best friend back."

            ch "[player_name]..."

            mc "So I'm not gonna waste any more of this precious time."
            mc "Come on, let's go see what the rest of this place has to offer!"

            pass

        "Aren't you happy to see me, too?": # sentimental, potentially unhealthy response
            show bg wonderland_dark with dissolve

            "You can't help your voice breaking as you look at Charlie with pleading eyes."

            mc "I've been so lonely without you, y'know that, Charles?"
            
            show charlie neutral with dissolve
            
            mc "Everyone's always so busy, but the one thing I was always sure of?"
            mc "It was that I could come back home to you, {w}\nsitting in your spot by the window, waiting for me."
            mc "I have NO ONE to talk to,{w} NOTHING on the foot of my bed when I wake up."

            show charlie shy with dissolve 

            mc "I can't even look at our pictures anymore!"
            
            "You wipe furiously at the tears rolling down your face as you try to get ahold of yourself."

            menu:
                "Aren't you lonely here without me?":
                    mc "I know this place is basically Wonderland, but surely you've missed me too..."
                    mc "Don't you miss curling up by my feet while I watch trashy T.V.? Or knocking over all the things on my desk?"

                    ch "..."
                    ch "Of course I miss you, [player_name]."
                    ch "But that doesn't change the reality of things."

                    "You shake your head, taking a resolute breath."

                    mc "As far as I'm concerned, the current reality of things is that you're here, and I'm here."
                    mc "I don't really care where we are, Charlie!"
                    mc "As long as we're together, I can be happy, I promise."
                    mc "So I'm not leaving you alone again!"

                    pass

                "Maybe I don't belong here, but then neither do you!":
                    $ charlie_bad_1 = True

                    show charlie angry with dissolve
                    ch "You're {i}really{/i} not listening, [player_name]!"

                    mc "Listening to what?!"
                    mc "To you telling me to leave after I'd just gotten you back?!"
                    mc "Do you really think I could just turn my back on you?"

                    show charlie shy with dissolve

                    ch "...{w=0.85}It's not about turning your back on anyone, [player_name]."
                    ch "This isn't real, it can't be."

                    mc "It looks pretty damn real to me!"
                    mc "And lemme tell you, I'm still aching from the fall I took from the world {i}dropped me{/i} SPLAT into this place."
                    mc "So, y'know what?"

                    show charlie neutral with dissolve

                    mc "I'm done arguing."
                    mc "I'm just gonna show you what a real good time we can have in a place like this instead!"

                    pass

    show charlie neutral_one_hand with dissolve 

    ch "Huh? No, I—"

    play music "/bgm/wonderland_theme.mp3" volume 0.85 fadein 4.0
    "You take his hand before he can say another word, a watery laugh escaping you as you pull him along the path, past rows upon rows of luminescent flora."
    
    mc "Loosen up, buddy!"
    mc "You're here with me again, and now we have this entire world to explore together!"
    mc "Totally beats the morning rush, if you ask me."

    ch "[player_name], you're not listening to me."
    show charlie angry with dissolve 
    ch "You can't stay here!"

    mc "Yes, I can! There isn't even a way out!"
    mc "{w=1.0}Maybe this was meant to be."
    mc "Like the universe wanted to give us some more time together."

    show charlie neutral_one_hand with dissolve

    ch "[player_name]..."
    ch "...{w=0.75}You know that's impossible. You don't belong he—"

    show charlie neutral

    "You cut him off before he can say the words you don't want to hear right now."

    play sound "/meeting_princess_6/dragged_steps.wav" volume 0.75 fadein 0.25 loop
    "You march on forward, taking Charlie in the direction of a rainbow mushroom cluster."
    "You look back to him over your shoulder as you walk, forcing a grin in an effort to lift his mood."

    jump meeting_princess_6

label meeting_princess_6:

    $ save_name = "Ch. 6: Meeting the Princess"

    scene bg blue_wonderland with dissolve
    mc "Look at those things! Are they native to this place?"

    stop sound fadeout 1.5
    
    $ renpy.music.set_volume(0.06, delay=0.85, channel="music")

    "The only reply you hear is a startled gasp before you feel yourself collide with something {i}poofy{/i}," 
    
    play sound "/meeting_princess_6/cloth_impact.wav" volume 1.5
    play sound2 "/meeting_princess_6/princess_gasp.wav" volume 1.5
    show black with flash
    pause 0.5

    play sound "/meeting_princess_6/collide_fall.wav" volume 0.3 fadein 0.25
    "...Sending yourself back to the ground in an inelegant tumble."

    stop music fadeout 1.0
    pr "Oh my—!"

    mc "{w=1}...{w=1}Urgh."
    mc "(Not again...)"

    pr "Now, what adorable thing has the cat dragged in this time~?"

    $ renpy.music.set_volume(0.5, delay=0, channel="music")
    play music "/bgm/princess_theme.mp3" fadein 5.0
    "An almost sing-songy voice rings above you, and before you can even look up, you feel a shadow looming over you."

    
    scene bg blue_wonderland_dark with eyesopen
    pause 1.0
    play sound "/sfx/twinkle1.mp3" volume 0.75 fadein 0.5
    show princess surprise_both_hands 
    with dissolve
    pause 1.0

    $ princess_name = "???"

    $ princess_name = "Princess"
    "She laughs at your astonishment, eyes dazzling with an amused curiosity."
    show princess neutral with dissolve

    "You can't help but get lost in the golden-crowned whirlwind of flouncy pink standing above you."

    mc "(Is that really a princess?)"
    mc "(Even her laugh was melodic.)"
    mc "(Do you think she can talk to birds?{w}\n...Should I ask?)"

    $ princess_name = "Princess"

    show princess surprise_one_hand with dissolve

    pr "It isn’t often I find a poor, unfortunate, lost soul just lying on the ground so close to my castle!"

    show princess smile_one_hand
    pr "What brings you here then?"

    "You do a double take, glancing behind before realizing that she's been talking about {i}you{/i}." 

    mc "Me? Uh, I..."
    mc "Oh, wow. You’re really pretty."
    
    pr "Naturally! Anything less than perfection is hardly worth the effort, no?"

    pr "{i}However{/i} did you make it here in such a state anyway? You'd never have been permitted past my gates, you poor thing."
    
    show princess neutral
    scene bg castle_exterior_dark with dissolve
    
    play sound "/meeting_charlie_5/clothing_rustle.wav" volume 0.4 fadein 0.25
    "Suddenly feeling even more out of place, you scramble up, dusting yourself off. You eye the massive pink doors looming above you."

    play sound2 "/sfx/twinkle2.mp3" volume 0.7 fadein 0.25
    show bg castle_exterior 
    with dissolve

    $ renpy.music.set_volume(1.0, delay=1.5, channel="music")
    stop sound2 fadeout 2.0
    pause 1.0
    
    mc "I don’t really know myself; I was just with a friend and—"

    "You finally realize that your hand has slipped from Charlie's and turn back."

    show bg blue_wonderland with dissolve

    "He may as well have vanished into thin air."

    $ renpy.music.set_volume(0.75, delay=1.5, channel="music")
    mc "I— He was right here, I don't underst—"

    show bg castle_exterior
    show princess surprise_one_hand
    with dissolve 

    pr "A friend! My, how quaint!" 

    show princess surprise_both_hands with dissolve
    pr "Who might that be? Everyone who resides here is, of course, acquainted with me, so I daresay I'll have met them."
    
    show princess smile_one_hand with dissolve
    "The princess leans down, very close, head tilted as she smiles and waves a graceful hand."

    mc "It's alright. I'm sure they're fine."
    mc "{w=1.0}(Okay, she’s a little close.)"
    
    show bg castle_exterior_dark
    show princess neutral
    with dissolve

    pause 0.75
    mc "(Her smile though... From here, it feels almost familiar...)"
    
    show princess smile with dissolve
    pr "If you say so~"

    show bg castle_exterior
    show princess smile_both_hands
    with dissolve
    pr "Well anyhow, no need to dwell on that insignificant nonsense now that you’ve met the only one you'll ever need around here!"

    show princess surprise_one_hand with dissolve
    pr "Now, first order of business, we must get you out of those rags!"
    
    mc "({i}Rags?{/i})"

    "You look down at yourself."

    show princess neutral_one_hand with dissolve
    mc "(I guess I must seem like a beggar in comparison, huh? Her shoes alone are probably worth more than my entire lifestyle.)"
    mc "I didn’t bring a change of clothes."
    
    show princess surprise_both_hands with dissolve
    "The princess gives a high, tinkling laugh in response."
    
    pr "Aren't you lucky to have run into me, then!"

    show princess smile_one_hand with dissolve 
    pr "No need to worry your poor, little self about that."
    pr "You'll be coming to join me in the castle. We'll get you fixed up right away."
    
    show princess neutral with dissolve
    mc "(Is there really time for this? I need to find Charlie.)"
    mc "That's very kind of you, but I really should go check on my friend."

    "You pull your gaze away from hers as you move to leave."

    hide princess with dissolve
    show bg castle_exterior_dark with dissolve
    pause 0.5

    $ renpy.music.set_volume(0.1, delay=1.0, channel="music")
    play sound "/sfx/suspense_reaction.mp3" volume 0.5
    show bg castle_exterior 
    with flash_princess
    
    pr "Oh, there's no need to concern yourself with all that!"

    $ renpy.music.set_volume(0.75, delay=1.0, channel="music")
    show princess smile_both_hands with dissolve
    pr "I can handle it all. After all, I do know everyone who knows anyone around here!"

    show princess surprise_one_hand with dissolve
    pr "Aaaaand I'm an exceptionally generous host!"
    pr "You'll be fed, watered, and dressed in something far more suitable, with a touch of sparkle to finish."
    show princess smile_both_hands 
    pr "I’ve a lovely ensemble and jewelry that would suit you perfectly!"

    show bg castle_exterior_dark with dissolve
    mc "(I don’t even remember the last time I was given a gift...)"

    show princess neutral with dissolve
    mc "(But she’s so pink and sparkly. I could never pull off her kind of clothing.)"
    mc "{w=1}(...Would be nice to see what she means though, maybe.)"

    show bg castle_exterior with dissolve
    mc "That sounds lovely, but maybe after I—"

    show princess angry with dissolve
    "The Princess' face darkens slightly before she huffs and begins to turn away."
    pause 0.75 

    $ renpy.music.set_volume(0.0, delay=0.5, channel="music")
    show bg castle_exterior_dark with dissolve
    pr "Honestly, turning down royalty?"
    pr "How unbecoming."


    play sound "/meeting_princess_6/heels_walking.mp3"
    pause 1.0
    stop sound fadeout 0.5
    show princess neutral_one_hand with dissolve
    pr "But because I'm true to my word, as your {i}gracious{/i} host,{w=0.75}\nand only friend in sight, really,{w=1}\nI'll get everything ready for when you get tired of walking around in {i}all that{/i} and come knocking."
    
    show princess surprise with dissolve
    pr "You best make up your mind quickly, though!"

    hide princess with dissolve
    play sound2 "/meeting_princess_6/fabric_whoosh.wav" volume 0.75 fadein 0.25
    show bg castle_exterior 
    with flash_princess
    "She swivels toward the castle entrance, not even sparing another glance over her shoulder."

    play sound "/meeting_princess_6/heels_walking.mp3" loop
    pr "Use the door knocker once you've come to your senses and someone will come fetch you."
    
    stop sound fadeout 3.0
    play sound2 "/meeting_princess_6/castle_door.wav" 
    pr "Ta ta~!"

    "The princess saunters back into the castle, humming as the doors slam shut behind her."

    $ renpy.music.set_volume(0.75, delay=3.0, channel="music")
    mc "{w=1.0}(...Rich people.)"

    jump meeting_teddy_7

label meeting_teddy_7:

    $ save_name = "Ch. 7: Meeting Teddy"

    scene bg blue_wonderland_dark with fade
    "After that unsolicited encounter with the land's reigning primadonna, you find yourself back on one of the paths, picking some lint off of your clothes."

    play sound "/meeting_teddy_7/walking.wav" fadein 0.5 

    mc "(Fine, maybe I haven't done laundry in a while, but surely these are a step above {i}rags{/i}...)"

    "You shake your head away from useless thoughts, bringing your attention back up to the scenery before you."
    show bg blue_wonderland with dissolve
    $ renpy.music.set_volume(0.4, delay=2.0, channel="music")

    mc "(If I was a magical spirit cat, where would I go to hide from a sparkly princess?)"

    mc "Charlie?"

    play sound "/meeting_teddy_7/walking.wav" volume 1.2 

    mc "CHAR{w=0.5}-LIEEEEEE!"

    "You give a few sheepish looks to a couple toffee-looking squirrels that startle at your hollering."

    mc "Sorry. I'm just looking for my friend, you see."
    mc "Maybe you know him?"
    mc "About yay high, {w}\nmay or may not be cloaked, {w}\nprobably sulking about in the shadows?"

    "In your futile attempts at gathering clues from the nearby fauna, you don't notice the next unlucky obstacle until it's too late."

    $ renpy.music.set_volume(0.1, delay=0.5, channel="music")
    play sound "/meeting_princess_6/fabric_whoosh.wav"
    show black with flash
    mc "Oof!"

    "It sends you stumbling back, though luckily whatever {i}it{/i} was happened to be soft and squishy enough to keep you on your feet this time."
    show bg blue_wonderland_dark
    hide black with dissolve

    mc "(I swear that wasn't there before.)"
    mc "(...Wait, what did I just bump into?)"
    mc "I don't feel a bruise forming so it couldn't have been one of those lollipop trees-"

    show teddy sprite with flash_teddy
    
    stop music fadeout 0.25
    play sound "/sfx/comedic_jumpscare.mp3"
    td "Sorry ma'am!"

    $ doll_name = "Floating Kid?!"
    $ renpy.music.set_volume(0.75, delay=0, channel="music")

    play music "/bgm/teddy_theme.mp3" fadein 4.5
    mc "AHHHHH!"

    show teddy frown_tilt with flash_teddy
    td "AHHHHH!"

    "You nearly trip over your own feet backing away from the {i}armed and floating doll{/i}, who, in all fairness, seems equally frightened by your scream."

    show bg blue_wonderland with dissolve

    $ renpy.music.set_volume(1.0, delay=0.5, channel="music")
    mc "Floating! You—"
    mc "Why are you floating?!"

    show teddy frown with dissolve
    td "Hey! It's not nice to ask why someone's floating!"
    td "It's not like I ask why you're {i}walking!{/i}"

    "You stammer, wracking your head for a retort, but find yourself too astonished by the bizarre boy before you."

    show teddy smile with dissolve
    td "But it's okay! Everyone makes mistakes, and I'd rather make a new friend today!"

    show bg blue_wonderland with dissolve
    td "I'm Teddy! What's your name?"

    $ doll_name = "Teddy"

    show teddy neutral_tilt with dissolve
    "He examines you with two unmistakably button eyes."

    td "You know, you kinda look like this other lady I see around sometimes."
    td "But she's always wearing these big, poofy clothes, so I don't think she even sees me most days."

    "Though he doesn't give a name, you have an inkling you know precisely who he's referring to."

    mc "I doubt she'd agree, but thanks, I guess."
    mc "I'm uh—"

    "You awkwardly withdraw what was supposed to be a handshake, settling for a little wave instead."

    mc "I'm [player_name]."

    show teddy smile with dissolve
    "The doll boy brightens instantly at your name, floating to your side to join you down the paths."

    play sound "/meeting_teddy_7/walking.wav" volume 1.3

    show bg wonderland with dissolve
    td "Wow! I had a friend named [player_name] too!"

    show teddy frown with dissolve
    td "I haven't seen her in so long, though. I wonder if she even remembers me..."

    "Just as animatedly, he deflates, floating ever-so-slightly slower beside you."

    $ renpy.music.set_volume(0.15, delay=1.0, channel="music")
    show bg wonderland_dark with dissolve
    show teddy frown_tilt with dissolve
    mc "It's almost funny, his little frown looks just like..."

    "You chuckle to yourself, squinting at Teddy and his stitched pout."
    
    mc "You remind me a lot of a friend I used to have, too."
    mc "His name was Theodore, but everyone also called him Teddy."
    mc "He was my next-door neighbour, and my best friend."

    show bg wonderland 
    show teddy smile 
    $ renpy.music.set_volume(0.4, delay=0.5, channel="music")
    with dissolve
    td "No way, me too!"
    show teddy frown
    td "But I like \"Teddy\" way better. \"Theodore\" sounds like it's for grown-ups, yuck!"

    "You can't help but giggle at his childish response."

    show teddy neutral with dissolve
    mc "(Teddy used to say the exact same thing, what are the odds?)"
    
    "You shake your head fondly at the memory of teasing your childhood friend relentlessly."
    "It would be too easy to get lost in nostalgia if it wasn't for this Teddy."

    show teddy frown_tilt 
    td "Don't laugh at me! You're just like my friend, [player_name]!"

    $ renpy.music.set_volume(0.1, delay=0.25, channel="music")
    play sound "/sfx/chime_glimmer.mp3" fadein 0.3
    scene bg wonderland_dark with flash_teddy
    "Something about his whiny tone rings more than a few bells."

    mc "(For a second there, I swear I heard...)"

    show teddy frown with dissolve

    "You stop walking, cocking your head and squinting at the Teddy floating in place."

    mc "(Y'know... Teddy also had ginger hair.)"
    mc "(And blue eyes.)"
    mc "(And that exact same pout.)"
    
    show teddy neutral with dissolve
    "You take a single step towards him, trying to connect the dots."

    mc "You couldn't be... right?"

    $ renpy.music.set_volume(0.02, delay=0.5, channel="music")
    show teddy neutral_tilt with dissolve
    mc "...{w=1}Teddy?"

    td "[player_name]?"

    mc "(If it's possible for Charlie to be here, then what are the odds that—)"

    show teddy neutral with dissolve
    mc "Do you still remember me? [player_name]?"
    mc "I think I might be the [player_name] you knew before too."

    mc "It's just been so long... I haven't seen my Teddy since we were 8, after I moved away."
    mc "Which is why you might not recognize me now, hah!"

    "A familiar ache builds up in your throat as you continue with a slight quiver."

    mc "I grew up!"
    show teddy frown with dissolve
    mc "But I'm still the same [player_name], I promise."
    mc "And I'd never forget you, Teddy."

    show teddy frown_tilt with dissolve
    "You wait for the recognition to arrive on Teddy's face as he peers down at you from where he floats."
    
    "After some gruelling moments, his face lights up with the same childlike wonder as earlier."

    show bg wonderland
    show teddy smile
    $ renpy.music.set_volume(0.8, delay=0.85, channel="music")
    with dissolve

    td "No way! [player_name]! It really is you!"

    "You smile away the tears beginning to form in your eyes."

    mc "So you recognize me?"
    mc "It's really you?"

    show teddy smile_tilt with dissolve
    td "Of course I do, and of course it is!"

    "He begins to float ahead of you in excitement, looking around from side-to-side."

    show teddy neutral_tilt
    td "Do you see any other \"me\"'s around here, huh?"

    show teddy smile with dissolve
    td "I missed you so much!"

    mc "I missed you more!"
    
    "You can't help the childlike huff that escapes you."

    mc "You promised to write to me! I never heard from you again!"
    
    show teddy frown with dissolve
    td "I'm sorry, [player_name]. I guess things got in the way, huh..."

    "Something about that line tugs at your chest, but you shove it aside."

    show teddy smile
    td "But not anymore!"

    mc "What do you mean?"

    td "Now that you're here, we can make up for all that lost time!"

    show teddy neutral with dissolve
    "Teddy develops a mischievous grin that dispels any lingering doubt you may have had."
    
    $ renpy.music.set_volume(0.3, delay=2.5, channel="music")
    td "Starting..."
    pause 1.25

    play sound "/sfx/cartoon_ding.mp3" fadein 0.25
    show teddy candy_hands with flash_teddy
    td "Now!"

    play sound "/sfx/whoosh2.mp3"
    hide teddy with dissolve
    stop sound fadeout 3.0
    "And just like when you were kids, Teddy takes off without warning, leaving you to catch up with him."

    mc "H-Hey! No fair, you got a headstart, cheater!"

    play sound "/meeting_teddy_7/grass_running.wav" volume 3.0  fadein 1.0
    "You chase after him without a second thought."

    scene bg green_wonderland with fade
    

    $ renpy.music.set_volume(1.0, delay=1.0, channel="music")
    mc "(Finally...)"

    menu: 
        "Gotcha!":
            stop sound 
            show bg green_wonderland_dark
            show teddy frown_tilt with flash_teddy
            play sound "/sfx/chime_glimmer.mp3" fadein 0.25
            pause 0.5

            show teddy smile
            $ renpy.music.set_volume(0.75, delay=1.0, channel="music") 
            with dissolve
            "Teddy yelps as you tag him, before dissolving into deeply contagious laughter."
            mc "(I haven't laughed like this in forever...)"

    show bg green_wonderland with dissolve
    td "Aw, man! You win!" 
    td "I demand a rematch!"

    "Still catching your breath, you smile up at him with a sorry expression."

    $ renpy.music.set_volume(0.4, delay=1.0, channel="music")
    mc "I don't know about that one, Teddy."
    show teddy frown with dissolve

    mc "This was fun, but I still have to go find Charlie, then get to work somehow."
    mc "(If I still have a job after this...)"

    play sound "/sfx/womp_womp.mp3"
    td "{w=1.5}Oh, work shmwork! You're such a grown-up now, what happened to my fun friend, [player_name]?"
    stop sound fadeout 1.5

    $ renpy.music.set_volume(0.15, delay=1.5, channel="music")
    show teddy frown_tilt with dissolve
    td "Remember when you'd come over and play? It would always cheer you up!"
    td "You look so tired now...{w}and I missed you!"
    td "So just one more game? {w=0.75}{i}Pleeeeease?{/i}"

    "You take a deep breath, willing yourself not to give in to Teddy's pleading eyes, before a shuffling in your periphery catches your attention."

    jump point_of_no_return
    
label point_of_no_return:

    $ save_name = "Interlude"
    
    scene bg blue_wonderland_dark with fade

    $ renpy.music.set_volume(0.01, delay=0.75, channel="music")
    play sound "/sfx/chime_glimmer.mp3" 
    show charlie neutral_hood 
    with flash_charlie
    ch "...!"

    pause 0.75
    show charlie shy with dissolve
    pause 0.5
    play sound "/meeting_princess_6/fabric_whoosh.wav"
    hide charlie with flash_charlie

    mc "(Charlie!)"

    show bg blue_wonderland with dissolve
    "Before you can bolt after him, Charlie disappears into a small forest of candied flora in the distance."

    show bg green_wonderland_dark with dissolve
    show teddy frown with dissolve
    "You turn to Teddy, suppressing a few obscenities in the face of the little boy, and force out what you hope is a cheeky grin."

    $ renpy.music.set_volume(0.75, delay=1.0, channel="music")
    mc "Why don't you warm up, Teddy?"
    mc "I'll catch up with ya later, after I go check on something!"

    show teddy frown_tilt
    td "You promise?"

    "He holds out a stitched-up pinky."
    "You link your littlest finger with his..."

    play sound "/meeting_teddy_7/grass_running.wav"
    mc "Promise."

    stop music fadeout 1.0
    "...then take off in Charlie's direction."
    
    scene bg wonderland with fade

    mc "CHARLIE!"
    show bg wonderland_dark with dissolve 

    mc "Dammit..."
    $ renpy.music.set_volume(0.55, delay=3.0, channel="music")
    play music "/bgm/choice_theme.mp3" fadein 5.0
    mc "I lost him."

    "You find yourself atop a hill overlooking the rest of this wondrous, vibrant land."
    show bg wonderland with dissolve

    "Time has flown, but it doesn't hit you until now just how {i}exhausting{/i} all the running around has been."
    
    show bg wonderland_dark with dissolve
    "You can't help but chuckle as you hunch over to catch your breath."

    mc "What the hell kind of day has this been, seriously..."

    "You glance up, finding your eyes wandering to the right."

    $ renpy.music.set_volume(0.35, delay=0.75, channel="music")
    show bg blue_wonderland with dissolve 
    "They follow the cascade of cotton candy-hued hills..."
    pause 0.5

    $ renpy.music.set_volume(0.15, delay=0.75, channel="music")
    show bg blue_wonderland_dark with dissolve
    "...that hold the time last spent with a precious pal."
    pause 0.5
    
    $ sepia_mode = True
    show bg blue_wonderland_twisted_dark at sepia_filter with flashback_charlie
    show charlie neutral_one_hand at sepia_filter with dissolve

    ch "..."
    ch "[player_name], I know this is a lot to take in."

    mc "Your eye."

    ch "...!"

    mc "You got that scar from a nasty stray, right before we rescued you."
    pause 0.75

    $ renpy.music.set_volume(0.55, delay=0.15, channel="music")
    hide charlie with dissolve
    
    $ sepia_mode = False
    show bg wonderland at sepia_filter with flashback_charlie

    pause 0.75
    
    $ renpy.music.set_volume(0.35, delay=0.75, channel="music")
    show bg pink_wonderland with dissolve
    "Your eyes trail up the pink-stained land gleaming with crystals..."
    pause 0.75

    $ renpy.music.set_volume(0.15, delay=0.75, channel="music")
    show bg castle_exterior with dissolve
    "...all the way up to a magnificent castle that towers above all."

    pause 0.75
    $ sepia_mode = True
    show bg pink_wonderland_dark at sepia_filter with flashback_princess
    show princess smile_both_hands at sepia_filter with dissolve
    pr "Well anyhow, no need to dwell on that insignificant nonsense now that you’ve met the only one you'll ever need around here!"

    show princess surprise at sepia_filter with dissolve
    pr "You best make up your mind quickly, though!"

    $ sepia_mode = False

    $ renpy.music.set_volume(0.55, delay=0.15, channel="music")
    hide princess with dissolve 
    show bg wonderland at sepia_filter with flashback_princess

    pause 0.5

    $ renpy.music.set_volume(0.35, delay=0.75, channel="music")
    "Finally, you gaze upon fresh green fields of youth..."
    show bg green_wonderland with dissolve
    pause 1

    $ renpy.music.set_volume(0.15, delay=0.75, channel="music")
    show bg green_wonderland_dark with dissolve
    "...where happier times live, with the friend you'd never forgotten."
    pause 0.75

    $ sepia_mode = True
    show bg green_wonderland_twisted_dark at sepia_filter with flashback_teddy

    show teddy frown_tilt at sepia_filter with dissolve
    td "Remember when you'd come over and play? It would always cheer you up!"
    td "You look so tired now...{w}and I missed you!"
    td "So just one more game? {w=0.75}{i}Pleeeeease?{/i}"

    hide teddy with dissolve
    $ sepia_mode = False
    show bg wonderland at sepia_filter with flashback_teddy

    $ renpy.music.set_volume(0.55, delay=0.15, channel="music")
    "Emotions well up in your chest as you look upon the horizon and recall the unforgettable encounters you've had in this peculiar land."

    show bg wonderland_dark with dissolve
    
    show charlie smile with dissolve
    "{b}{color=#D34444}A lost companion, found once more...{/color}{/b}"
    hide charlie with dissolve

    show princess smile with dissolve
    "{b}{color=#EF839E}Your wildest dreams made reality...{/color}{/b}"
    hide princess with dissolve

    show teddy smile with dissolve
    "{b}{color=#2EBDFB}The gateway to better times living only in memory...{/color}{/b}"
    hide teddy with dissolve

    jump final_choice

label final_choice: 

    $ save_name = "Final Choice"

    show charlie neutral at split_left
    show princess neutral at split_center
    show teddy neutral at split_right
    with dissolve

    "The inexplicable draw in your heart has become impossible to ignore."

    show bg wonderland_dark with dissolve 
    "For the first time, you are certain of where the road before you leads."

    show overlay with dissolve
    menu: 
        "{color=#ff9898ff}To the forest, reuniting with {b}Charlie at last.{/b}{/color}":
            $ renpy.music.set_volume(0, delay=0.0, channel="music")
            
            hide overlay
            hide princess
            hide teddy
            with dissolve

            show charlie neutral_hood at center with dissolve
            play ambient "/bgm/charlie_theme_cut.wav" fadein 0.1
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    $ renpy.music.set_volume(0.15, delay=0.5, channel="ambient")
                    play sound "/sfx/magic_shimmer.mp3"
                    pause 0.5
                    "Your ending has been written."
                    pause 2.0

                    jump charlie_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    stop ambient 
                    $ renpy.music.set_volume(0.55, delay=0.5, channel="music")
                    jump final_choice


        "{color=#fffad5ff}To the castle, where the {b}Princess{/b} awaits your presence.{/color}":
            $ renpy.music.set_volume(0, delay=0.0, channel="music")
            hide overlay
            hide charlie
            hide teddy
            with dissolve

            show princess smile_both_hands at center with dissolve
            play ambient "/bgm/princess_theme_cut.wav" fadein 0.1
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    $ renpy.music.set_volume(0.15, delay=0.5, channel="ambient")
                    play sound "/sfx/magic_shimmer.mp3"
                    pause 0.5
                    "Your ending has been written."
                    pause 2.0
                    jump princess_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    stop ambient
                    $ renpy.music.set_volume(0.55, delay=0.5, channel="music")
                    jump final_choice
            

        "{color=#93e8ffff}To the greener grass, for sunnier days with {b}Teddy.{/b}{/color}":
            $ renpy.music.set_volume(0, delay=0.0, channel="music")
            hide overlay
            hide charlie
            hide princess
            with dissolve

            show teddy candy_hands at center with dissolve
            play ambient "/bgm/teddy_theme_cut.wav" fadein 0.1
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    $ renpy.music.set_volume(0.15, delay=0.5, channel="ambient")
                    play sound "/sfx/magic_shimmer.mp3"
                    pause 0.5
                    "Your ending has been written."
                    pause 2.0
                    jump teddy_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    stop ambient
                    $ renpy.music.set_volume(0.55, delay=0.5, channel="music")
                    jump final_choice        

label princess_route_8:

    $ save_name = "Epilogue: Fairest of Them All"

    stop ambient
    stop music
    $ renpy.music.set_volume(0.55, delay=0.0, channel="music")

    play music "/bgm/princess_ending.mp3" fadein 1.0

    scene bg castle_exterior with fade

    "You arrive at the castle entrance. Even looking up at the tall doors fills you with a strong sense of inadequacy."

    mc "(Do I just knock? This place is {i}way{/i} too fancy for me.)"

    show bg castle_exterior_dark 
    play sound "/princess_route_8/castle_knock.wav"
    with dissolve
    "One firm thump of the door-knocker is enough to echo through the gates."
    play sound "/princess_route_8/castle_door_open.mp3"
    "Almost instantly, there's a scramble of panicked rustling from within. You're ushered inside not even a moment after the doors open."

    scene bg castle_interior_coveredmirror with fade

    $ renpy.music.set_volume(0.2, delay=1.0, channel="music")
    "...And find yourself left alone in a very, very bright pink room."

    mc "(Funny, I almost miss the colourful eyesore of the world outside.)"
    pause 1.0

    show bg castle_interior_coveredmirror_dark with dissolve
    play sound "/meeting_princess_6/heels_walking.mp3" loop
    
    pause 1.0
    play sound2 "/princess_route_8/door_slam.mp3" volume 0.35
    with flash_princess

    mc "...!"

    play sound3 "/sfx/twinkle1.mp3" volume 0.75 fadein 0.5
    show princess smile_one_hand with dissolve
    stop sound fadeout 3.0

    "The Princess makes her grand entrance, still issuing orders to one of her many staff."
    pr "—and set that table, promptly."

    show princess neutral with dissolve
    "When her eyes land on you, one could only describe her as inexplicably pleased with herself."

    show princess smile_both_hands with dissolve
    pr "Welcome [player_name]!"
    show princess neutral_both_hands
    pr "I knew you had a little smarts in that head of yours!"

    mc "Thanks again for the invite." 
    mc "This room is very... {w}pink!" 
    
    show bg castle_interior_coveredmirror with dissolve
    show princess surprise_both_hands

    $ renpy.music.set_volume(0.4, delay=0.5, channel="music")
    pr "I know, isn't it lovely?"

    pr "And you will have your very own room here! How exciting."
    
    play sound "/sfx/record_scratch.mp3" fadein 0.5
    $ renpy.music.set_volume(0.0, delay=0.25, channel="music")
    "You blink in confusion."

    mc "Oh, I’m just visiting for the day."

    play sound "/meeting_princess_6/heels_walking.mp3" volume 0.75
    play sound2 "/morning_rush_1/blanket_shuffling2.wav" loop 
    show princess smile with dissolve

    "The princess laughs, stepping into a closet and rummaging around."
    stop sound fadeout 1.0
    pause 0.75

    $ renpy.music.set_volume(0.15, delay=0.5, channel="music")
    hide princess with dissolve

    pr "Don’t be silly." 
    pr "How could you leave? Anything you could ever want is right here."

    show bg castle_interior_coveredmirror_dark with dissolve
    mc "..."
    mc "(I guess she isn’t wrong?)"

    pause 0.5
    stop sound2 fadeout 0.5
    show princess surprise_both_hands with dissolve

    play sound "/morning_rush_1/bag_thud.wav"
    "The princess emerges from the closet moments later, shoving a pink dress into your hands with a dazzling grin."

    show bg castle_interior_coveredmirror with dissolve

    $ renpy.music.set_volume(0.25, delay=0.25, channel="music")
    pr "Well? Go on and change!"
    stop sound fadeout 1.0 

    show princess smile_both_hands
    pr "It’s pink, just like me. We’ll match!"

    mc "Wait, for me?"
    mc "No, no. {w}I couldn't—"

    $ renpy.music.set_volume(0.05, delay=1.5, channel="music")
    pause 1.0
    show princess smile with dissolve
    pr "Of course it's for you, silly."
    
    stop music fadeout 0.8

    show princess smile at zoom with dissolve  
    
    "The Princess leans in closer, her gaze unsettling."
    $ renpy.music.set_volume(0.25, delay=0.5, channel="music")
    play music "/bgm/princess_end_song.mp3" fadein 1.0
    
    show princess neutral at zoom
    show bg castle_interior_coveredmirror_dark with dissolve

    pause 0.75 

    pr "All of it is for you."

    $ renpy.music.set_volume(0.4, delay=0.75, channel="music")
    pr "Anything, and everything, {w}\nthat you could ever possibly want..."

    $ renpy.music.set_volume(0.65, delay=1.0, channel="music")
    pr "{w=0.75}...[player_name]."

    hide princess with dissolve

    show bg castle_interior_coveredmirror with dissolve
    "With a flick of her wrist, the princess whisks the sheet away from the mirror."
    pause 0.35

    play sound "/meeting_princess_6/cloth_impact.wav" volume 1.8
    show bg castle_interior_nomirror 
    with dissolve
    
    pause 0.25
    play sound2 "/sfx/chime_glimmer.mp3" volume 0.65
    show mirror sprite at zoom_out with flash_princess

    pause 0.75
    
    "There you stand beside her, the two of you framed in gilded glass."

    hide mirror with dissolve
    "She holds the dress over your body, sizing you up in the mirror."
    pause 0.75

    show princess neutral at left with dissolve

    pr "It's perfect, isn't it?"

    "The princess smiles at your reflection, her lips tilting up in a familiar way."
    "For the first time, you notice how similar some of your features are."

    show mc princess_1 at right with dissolve
    "Studying her expression, you try to mimic her smile."
    
    pause 1.0
    hide mc
    show princess smile_both_hands 
    with dissolve

    pr "Well, put it on then!"
    
    play sound "/meeting_princess_6/heels_walking.mp3" volume 0.5

    "She leaves the dress in your hands, strolling over to the door."

    hide princess with dissolve
    stop sound fadeout 1.5

    pr "Don’t keep me waiting too long~"

    play sound "/princess_route_8/gentle_door.mp3"
    "With a rustle of silk, the door closes with a gentle click—"
    "and she's gone."

    "You meet your own gaze back in the glass, and the difference is striking now that you're alone:" 
    show bg castle_interior_nomirror_dark with dissolve
    "The polished appearance you lack; the poise you couldn't fake if you tried."

    $ renpy.music.set_volume(0.3, delay=0.5, channel="music")
    mc "(Can I really wear something so pink and eye-catching?)"
    mc "(Even if I put it on, it won’t look as good on me.)"
    
    "You glance over at the closed door, knowing the Princess waits behind it."
    
    play sound "/princess_route_8/getting_dressed.mp3"
    mc "Just hurry up, [player_name]. Stop overthinking."
    mc "(She wouldn't think twice about this.)"

    pause 1.5

    "You examine your appearance in the mirror, running your hands over the new outfit."

    $ renpy.music.set_volume(0.55, delay=1.5, channel="music")
    stop sound fadeout 1.0
    
    mc "This is kind of pretty, I think. Maybe I should put a little more effort in the mornings."
    pause 1.0
    play sound "/princess_route_8/knock_gentle.mp3"

    "A dainty knock sounds on the other side of the door."

    pr "Are you finished? I’m coming in!"

    show bg castle_interior_nomirror with dissolve
    show princess neutral with dissolve
    play sound "/meeting_princess_6/heels_walking.mp3" volume 0.65 fadein 0.5

    "Stepping back inside, the Princess looks you over." 

    pr "She hums with a half-hearted satisfaction."
    stop sound

    show princess neutral_one_hand with dissolve
    pr "Well... {w=1}it’s certainly a {i}start!{/i}" 

    show princess surprise_both_hands 
    $ renpy.music.set_volume(0.65, delay=0.5, channel="music")
    with dissolve
    pr "But don’t you just feel so much better already?"

    show bg castle_interior_nomirror_dark
    hide princess 
    play sound "/meeting_princess_6/heels_walking.mp3" volume 0.65 fadein 0.5
    with dissolve

    "She steps in front of you, blocking your view of the mirror while throwing the cover back on."
    stop sound 
    play sound "/meeting_princess_6/cloth_impact.wav" volume 2.25

    show bg castle_interior_coveredmirror_dark with dissolve

    mc "(Oh, okay.)"
    mc "(I wasn’t really done looking, but I guess it {i}is{/i} her mirror?)"
    
    pause 0.75

    show princess smile_both_hands with dissolve
    pr "No need for that thing anymore!"
    show princess smile_one_hand with dissolve
    pr "At least not while I'm here to give your lucky little self allll the tips you could possibly need!"

    show princess neutral_one_hand
    mc "Ah, alright then."
    mc "I’m just not sure if stuff like this really suits me."

    $ renpy.music.set_volume(0.75, delay=1.0, channel="music")
    show princess surprise_both_hands 
    with dissolve

    pr "Not {i}yet{/i}, it doesn't!"
    pr "But just you wait, the makeover has yet to be completed."
    
    show bg castle_interior_coveredmirror_darker with dissolve
    hide princess with dissolve

    play sound "/princess_route_8/makeup_face.mp3" volume 1.5 fadein 0.5
    pause 1.5

    pr "We’ll just have to give you a little makeup, {w=0.85}fill in those gaunt cheeks."

    $ princess_mode =  True
    show mc princess_filtered_1 at princess_filter with dissolve

    pr "Isn’t this just so. {w=0.5}Much. {w=0.5}Better!"

    mc "Really? Do I look pretty now?"

    hide mc with dissolve

    show princess smile_both_hands with dissolve
    stop sound fadeout 0.75
    "The Princess laughs, a hand flying up to cover her mouth."
    "Your eyes catch on her nails: perfectly groomed and lacquered."

    pr "Are you seriously doubting me?"

    show princess surprise_one_hand with dissolve
    pr "Why, we could almost be twins!"

    show princess smile_one_hand
    pr "We’ll have your nails done of course—there’s absolutely no room for sloppiness."

    play sound "/princess_route_8/tinkering.mp3" fadein 0.7
    play sound2 "/princess_route_8/awful_saw.mp3" volume 1.5 fadein 2.0
    show bg castle_interior_coveredmirror_evendarker
    hide princess with dissolve

    pause 2.5
    
    show mc princess_2 at princess_filter with dissolve

    stop sound fadeout 1.5
    stop sound2 fadeout 0.75
    "You admire your nails, freshly painted with a coat of bubblegum pink."

    mc "(I wonder why I was so hesitant before.)"
    mc "(I look so much better~!)"

    hide mc with dissolve

    $ renpy.music.set_volume(0.8, delay=0.5, channel="music")
    show princess smile_one_hand with dissolve
    pr "That’s more like it!" 

    show princess surprise_one_hand
    pr "Now, for a finishing touch:"

    $ renpy.music.set_volume(0.2, delay=3.0, channel="music")
    play sound "/meeting_princess_6/heels_walking.mp3" volume 0.5 fadein 2.0
    show bg castle_interior_coveredmirror_neardarkest 
    hide princess with dissolve

    pause 2.0
    stop sound fadeout 0.5
    
    pr "Every princess needs a signature look, and it’s never complete without lipstick!"
    pr "Lucky for you, I’ve got just the thing!"

    "She pulls out a lipstick bullet from the nearby vanity—one that matches the shade on her lips perfectly."
    pause 0.85

    show princess lipstick with dissolve

    mc "Isn’t this {i}your{/i} colour? Are you sure it matches me?"

    "The Princess' lips twist into a wicked smile."

    pr "{w=0.75}{i}Ours{/i} now."

    play sound "/princess_route_8/lipgloss.mp3" volume 3.0 fadein 0.25
    pause 0.85
    show princess lipstick_smear with dissolve

    pr "Perfect."
    hide princess with dissolve
    stop sound

    pr "Aren’t you glad you decided to stay~?"

    play sound "/princess_route_8/horror_shrill.mp3" fadein 1.5
    $ renpy.music.set_volume(0.9, delay=1.5, channel="music")
    show mc princess_3 at princess_filter 
    with dissolve

    pr "There’s absolutely no reason to be elsewhere!"

    mc "You’re right!"
    mc "It’s so nice here, I can’t imagine why I’d want to go back to that tiny, decrepit apartment."

    hide mc
    show princess smile_both_hands with dissolve

    mc "Thank you so much, your Highness. I really appreciate everything!"
    mc "I hope my time here will let me grow to be just like you."
    mc "(Just like I always dreamed of.)"

    pause 0.75

    play sound "/sfx/chime_glimmer.mp3" fadein 0.2
    show princess surprise_both_hands
    with flash_princess

    "You smile at the Princess, watching your own smile reflected back in her face."
    mc "(No wonder the mirror wasn't necessary anymore!)"

    mc "What’s next then?"

    show bg castle_interior_coveredmirror_darkest with dissolve
    hide princess with dissolve

    play sound "/princess_route_8/tool_start.mp3" volume 0.8 fadein 1.5
    pr "Oh, we still have much left to do!"
    pause 0.5

    play sound2 "/princess_route_8/whirring.mp3" volume 1.4 fadein 0.5 loop
    pr "Let’s make sure we fix those pesky, sad, and gray eyebags you have." 
    pause 0.5
    $ renpy.music.set_volume(0.0, delay=5.0, channel="sound2")
    pr "Maybe sharpen those cheekbones!"
    play sound3 "/princess_route_8/buzzsaw.mp3" volume 0.45 fadein 1.0 loop 
    pause 2.0

    show princess surprise_one_hand with dissolve
    pr "Anything less than perfection is not acceptable!"
    $ renpy.music.set_volume(0.05, delay=3.5, channel="sound3")
    pause 1.0

    $ renpy.music.set_volume(0.6, delay=2.5, channel="sound2")
    show princess neutral with dissolve
    pause 1.5

    play sound4 "/sfx/comedic_jumpscare.mp3" fadein 0.2
    show mc princess_4 at princess_filter with flash

    mc "Whatever you say!" 

    play sound "/princess_route_8/tinkering.mp3" fadein 0.7
    play sound "/princess_route_8/painful_screech.mp3" volume 0.35 fadein 3.0 loop
    mc "We have all the time in the world here now."
    $ renpy.music.set_volume(1.0, delay=1.5, channel="sound2")

    pause 2.5
    
    stop sound fadeout 0.5
    stop sound2 fadeout 0.5
    stop sound3 fadeout 0.5
    stop sound4 fadeout 0.5
    $ renpy.music.set_volume(0.5, delay=0.5, channel="music")

    scene bg end_frame_nocrack with fade 
    pause 0.5
    show princess_ending at ending_text_pos with dissolve 
    pause 1.5
    
    stop music fadeout 0.2
    play sound "mirror_break.wav" fadein 0.2
    show ending_screen 
    with flash_princess
    
    pause 2.0
    "Or is it ever?"

    jump credits

label teddy_route_8:

    $ save_name = "Epilogue: Forever in Everland"

    stop ambient
    stop music
    $ renpy.music.set_volume(0.55, delay=0.0, channel="music")

    play music "/bgm/teddy_ending.mp3" fadein 1.0

    scene bg green_wonderland with fade

    mc "(Shoot, where did he go?)"
    mc "TEDDY?"
    mc "Teddy! I'm back, let's play!"

    "You spot him at the bottom of one of the hills, slumped down on the grass."

    $ renpy.music.set_volume(0.3, delay=1.5, channel="music")
    show bg green_wonderland_dark with dissolve
    mc "Huh? Is he... {w=0.5}crying?"

    "You take a careful step in his direction, careful not to startle him, and hear his sobs grow clearer."
    
    $ renpy.music.set_volume(0.05, delay=0.5, channel="music")

    play sound "/teddy_route_8/little_boy_whiny_cry.mp3" volume 0.2 fadein 0.5 loop
    show teddy frown_tilt with dissolve

    td "[player_name] is taking so long..."
    td "I bet she's not even coming back, is she?"

    $ renpy.music.set_volume(0.05, delay=0.5, channel="sound")

    "Unsure of what to say, you stay back and let him cry it out for a second."

    $ renpy.music.set_volume(0.15, delay=0.25, channel="sound")
    "Unfortunately, the longer you wait, the more upset he seems to become."

    show bg green_wonderland_twisted_dark
    show teddy crying
    $ renpy.music.set_volume(0.8, delay=0.6, channel="sound")
    with dissolve

    td "WAAAA! Where are youuuu, [player_name]?!?"
    td "Did you leave me again?"

    "He lets out a loud sniffle, batting at the grass with his lollipop."

    td "You can have anything here! Why won’t you stay with me?!"
    td "Look—!"
    td "{i}SNIFFLE{/i}"

    play sound2 "/teddy_route_8/candy_dropping.mp3" volume 0.5 fadein 0.5 loop 
    td "Even my tears turn into candy when I'm sad, \nso nothing stays forever bad!"

    td "So why didn't you come baaaaaack, [player_name]?!?! {w=0.85}WAAAAAA"

    stop sound fadeout 1.5 

    "Teddy’s high-pitched cries cut through the air, accompanied by the soft clatter of candy falling to the ground."
    
    $ renpy.music.set_volume(0.2, delay=0.6, channel="sound2")
    hide teddy with dissolve

    show bg green_wonderland_dark with dissolve
    mc "Teddy..."
    
    play sound3 "/meeting_teddy_7/walking.wav" volume 0.8
    "You watch your old friend with an almost fond exasperation, shaking your head as you slowly make your way closer to him."

    mc "(Some things never change, huh? You're still a total crybaby.)"

    $ renpy.music.set_volume(0.6, delay=1.0, channel="music")
    show bg green_wonderland with dissolve
    mc "Hey! Teddy!"

    "You wave wildly in the air as you jog over to his side."

    stop sound 
    stop sound2 fadeout 0.35
    play sound "/sfx/cartoon_ding" fadein 0.4
    "Teddy immediately perks up, his frown turning upside-down as he floats up from his spot on the grass."

    stop sound3 fadeout 1.0
    play sound "/sfx/cartoon_ding.mp3" fadein 0.2
    $ renpy.music.set_volume(0.85, delay=1.0, channel="music")
    show teddy smile_tilt with flash_teddy
    td "[player_name]?!"

    "Both memories of your old friend and Teddy's infectious excitement in this moment tug at your heartstrings."
    "The scent of sweetness draws you closer and closer, and you can feel your own smile grow childlike alongside Teddy's." 

    td "Yippee!"
    td "You finally came back! I knew you would!"

    mc "(...Right.)"
    mc "Of course I did! I pinky-promised, didn't I?"

    show teddy smile with dissolve
    td "That's right!"
    td "Now we can play together forever and ever!!!"

    play sound "/teddy_route_8/cotton.mp3" 
    "You laugh, patting him on his soft, plush head."
    mc "Forever's a pretty long time, Teddy, but I suppose I can stay a bit longer."

    show teddy neutral
    td "Yeah, yeah, but you've gotta stick around for a long while."
    td "You can have anything here! It's always so bright and beautiful!"
    td "Plus, you'll never grow old with all this—"

    show teddy candy_hands with flash_teddy
    play sound "/sfx/chime_glimmer.mp3" fadein 0.2
    pause 0.5
    td "CANDY!"

    hide teddy
    $ renpy.music.set_volume(0.6, delay=1.0, channel="music")
    show bg green_wonderland_dark 
    with dissolve
    
    play sound "/teddy_route_8/pinata_candy.mp3" volume 0.6

    "You watch in astonishment as Teddy tosses heaps of candy in your direction, watching them land at your feet."
    
    mc "That's... {w=0.75}real candy...!"
    mc "(It's even branded...)"

    show teddy neutral with dissolve
    td "Duh. Obviously it's real candy, [player_name]."
    td "What's the point of fake candy?"

    "You bite back the urge to ask him if he can even eat candy."
    "Instead, you pick up a piece, unwrap it and plop it into your mouth."

    play sound "/sfx/twinkle2.mp3" fadein 0.5
    mc "...!"
    stop sound fadeout 1.5

    "The taste of citrus and sugar greets your tastebuds, and you turn to Teddy with wide eyes."

    $ renpy.music.set_volume(0.85, delay=1.0, channel="music")
    show bg green_wonderland
    mc "This is the best orange candy I've ever had!"

    show teddy smile with dissolve
    td "I know right?!"
    td "And the best part is: {w}I never run out, it's an endless supply!"

    "You quirk an eyebrow up at him as you unwrap another piece."
    show teddy neutral

    mc "For free?"
    mc "How does that even work?"

    show teddy neutral_tilt with dissolve
    "He shrugs, not even sparing a first thought, let alone a second."

    td "I dunno. But does it matter?"

    show bg green_wonderland_dark 
    show teddy neutral 
    $ renpy.music.set_volume(0.35, delay=1.0, channel="music")
    with dissolve
    "The simplicity with which he says that has you pondering on it for a second."

    mc "(Well, it's not like credit card debt exists here anyway.)"
    mc  "(And if Teddy has an endless candy supply, who am I to deny the magic, right?)"

    $ renpy.music.set_volume(0.85, delay=1.0, channel="music")
    show bg green_wonderland with dissolve
    mc "Huh. I guess not."

    show teddy smile with dissolve
    td "That's right! You don't have to worry about any of that boring adult stuff here with me."
    show teddy smile_tilt with dissolve
    td "So just come play with me for a bit longer!"

    show teddy neutral_tilt
    show bg green_wonderland_dark with dissolve 

    $ renpy.music.set_volume(0.5, delay=0.5, channel="music")
    "You feel the grin forming on your lips as you watch Teddy's expectant expression."
    mc "(You've always been impossible to say no to, huh, Teddy?)"

    $ renpy.music.set_volume(0.85, delay=1.0, channel="music")
    show bg green_wonderland with dissolve
    mc "Oh, alright, fine! I'll play hooky with you today."
    mc "They probably won't even miss me at work today. I mean, I sure aren't!"
    
    show teddy smile with dissolve
    "You laugh with Teddy as you spit out those words, your shoulders feeling lighter than you have in years."

    mc "Yeah... {w}screw work!"
    mc "I hate that place anyway! Screw taxes and all that!"

    td "Yeah, screw it! Who cares?!"
    "His laughter rises as he copies you, throwing adult responsibilities he probably does not have to the wind."
    
    stop music fadeout 3.5
    play sound "/teddy_route_8/long_shimmer.mp3" volume 0.7 fadein 2.0
    "You can't help but simply laugh along with him, letting the wind carry your worries away in the sweet, sweet air."
    pause 2.0
    stop sound fadeout 3.0
    play music "/bgm/teddy_end_song_1.mp3" fadein 0.5

    scene shot teddy_1 with fade

    $ renpy.music.set_volume(0.4, delay=1.0, channel="music")
    pause 0.5
    play sound "/teddy_route_8/boy_laugh_1.mp3" fadein 1.0
    "Time flies when you're with Teddy, lively days blending into beautiful nights."

    td "Even the sky changes whenever you want!"
    td "With some practice, I'm sure you'll be able to float just like me and reach for the stars."

    mc "I don't know about that one, Teddy."
    mc "I don't think I have the same powers you do. I'm not special, or anything."

    td "WRONG!"

    mc "Huh?"

    td "Not with {i}that{/i} attitude, you won't!"
    td "You just have to {i}believe{/i}, [player_name]."
    td "That's the magic of this place!"

    "He whirls around in the air, stopping to pose and point at the night sky."

    td "There's no real sun to tell you you're late, or make you feel tomorrow creeping up."
    td "Time never has to move forward again, if you don't want it to!"
    
    "He turns to you once more, taking your hand as he begins to float up higher."

    td "So if you wanna fly—"

    $ renpy.music.set_volume(0.95, delay=3.0, channel="music")
    td "FLY!"

    "You let him whisk you off, laughing as you run alongside him."

    $ renpy.music.set_volume(0.125, delay=0.5, channel="music")
    mc "(The way he speaks and the words he says...)"
    mc "(It's straight out of a storybook.)"

    $ renpy.music.set_volume(0.75, delay=0.5, channel="music")
    "You allow yourself one last wistful breath before you let the moment sweep you right off your feet."

    scene shot teddy_2 with fade 

    $ renpy.music.set_volume(0.5, delay=1.0, channel="music")
    pause 0.5
    play sound "/teddy_route_8/boy_laugh_2.mp3" fadein 1.0 

    $ renpy.music.set_volume(0.3, delay=0.5, channel="music")
    td "Aren't they pretty, [player_name]?"
    td "All these flowers are ours too!"
    td "We can make flower crowns just like we used to, and eat candy until our bellies ache without a care in the world."
    
    mc "That sounds awesome, Teddy!"

    td "Yeah, it does!"
    td "Every day of the week, all the time!"

    $ renpy.music.set_volume(0.2, delay=0.5, channel="music")
    mc "Yeah..."
    $ renpy.music.set_volume(0.05, delay=0.5, channel="music")
    mc "Every day..."

    "And true to your promises, you do so."
    "Day after day."
    "After day."

    stop music fadeout 3.0

    "{w=1.0}After... {w}day."

    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    play music "/bgm/teddy_end_song_2.mp3" volume 0.75 fadein 3.5

    scene shot teddy_3 with fade
    play sound "/teddy_route_8/child_cackle.mp3" fadein 1.0

    td "What are you waiting for, [player_name]?!"
    td "Let's go to more places! The further we go, the more fun we have!" 
    td "You wouldn't wanna go back to all that stuff from outside, right? Like before?"
    td "Blegh!" 

    $ renpy.music.set_volume(0.7, delay=1.5, channel="music")
    "You muster up a smile for Teddy, but it doesn't quite reach your eyes."
    "Or at least, you don't think it does."
    "It's been a while since you've fixed yourself up for work in front of the mirror."

    mc "Sorry, Teddy. I must've zoned out for a second there."

    "You follow him through the land as per usual, but find that your mind is elsewhere today."

    $ renpy.music.set_volume(0.3, delay=1.0, channel="music")
    mc "(...When {i}is{/i} today?)"

    "You wonder how much time has passed as Teddy takes you across the peaks and valleys you've now grown used to."
    "It's uncertain whether it's the day or the scenery itself that has lost its lustre, but amidst the strange flatness of it all, you can't help but wonder..."

    $ renpy.music.set_volume(0.1, delay=1.5, channel="music")
    mc "(What would happen if I told Teddy \"no\" for once?)"
    mc "(What would I even do if I'm not playing along with our game anymore?)"

    "Though you voice none of these concerns, Teddy remains as perceptive as ever."
    
    td "Hey, why'd you stop smiling, [player_name]?"
    
    mc "I'm sorry, Teddy. Head in the clouds today, I guess."

    "Teddy huffs, button eyes twisting with frustration."

    td "You're zoning out a lot today, [player_name]!"
    td "We're supposed to be playing together!"

    mc "I know, I'm so—"

    $ renpy.music.set_volume(0.65, delay=1.0, channel="music")
    td "No, you're not! And it's not fair!"
    td "Who else is gonna play with you, huh?!"
    td "Your dead cat?!"

    "You're taken aback by his outburst, but it's those words specifically that hit way too close for comfort, even with Teddy."

    mc "Hey! Don't you talk about Charlie like that!"

    td "Charlie this, Charlie that!"
    td "I'm so sick of that stupid cat, he's not even here!"
    td "Just forget about Charlie already, [player_name]!"

    "You feel your world slowly go white with anger as Teddy rattles on."

    $ renpy.music.set_volume(0.8, delay=1.0, channel="music")
    mc "Teddy, that's ENOU—"

    td "No! You've been like this every day!"
    
    "He takes your hand and begins dragging you along the trail before you can react."

    td "So, y'know what? Come with me!"
    td "I'll find you a new Charlie."
    td "TEN new Charlies, if you want!"
    td "Then we can finally go back to playing together!"

    $ renpy.music.set_volume(0.4, delay=1.5, channel="music")
    td "{w=1.5}Just like you promised."

    scene shot teddy_4 with fade
    $ renpy.music.set_volume(0.2, delay=1.0, channel="music")

    "Day after day drones on."
    "You sincerely hope they do, at least."
    "Nowadays, it's impossible to tell if even the sunrise or sunset is real."
    "It's only the same games, in the same places, every single minute of every hour of every would-be day."
    
    play ambient "/teddy_route_8/eerie_whispers.mp3" volume 0.5 fadein 1.0 loop
    td "Why don't you want to play with me anymore?!"
    td "I thought you wanted to forget all that stupid adult stuff and have fun all day long."

    mc "(...)"
    show shot teddy_4_fading with dissolve
    $ renpy.music.set_volume(0.35, delay=1.0, channel="music")

    "You stare at Teddy, lips parted but unable to croak out a sound."
    "Talking to him has gotten harder and harder."
    "You watch him ramble on and on, but it's as if you can't tell where you end and this world around you begins."

    td "I gave you everything so you wouldn't have to go back to your miserable, boring life, and you're still acting like a baby!"

    show shot teddy_4_fading_dark with dissolve
    "You'd laugh at his temper tantrum, if you could."
    "But you feel nothing but {i}stuck{/i}."
    "In place.{w}\nIn time.{w}\nIn this world."

    $ renpy.music.set_volume(0.25, delay=1.0, channel="music")
    "So you stay and listen."

    td "See! No one CARES."
    td "Look around you, [player_name]!"
    td "Nobody wants a washed-up grownup who can't keep up with life anymore just because you had no other friends but your cat."
    
    "Forever,"
    $ renpy.music.set_volume(0.15, delay=1.0, channel="music")
    show shot teddy_4_fading_last with dissolve
    td "You're ruining everything just like you always do!"

    $ renpy.music.set_volume(0.1, delay=1.0, channel="music")
    "and ever,"

    td "No wonder you have nobody."
    td "If I wasn't here with you, you'd be all alone again."

    show shot teddy_4_blank with dissolve
    $ renpy.music.set_volume(0.05, delay=1.0, channel="music")
    "{w=1.5}and ever."

    $ renpy.music.set_volume(0.0, delay=3.5, channel="music")
    pause 2.5

    scene bg end_frame_nocrack with fade 
    pause 0.5
    show teddy_ending at ending_text_pos with dissolve 
    pause 1.5
    
    stop music fadeout 0.2
    play sound "mirror_break.wav" fadein 0.2
    stop ambient 
    show ending_screen 
    with flash_teddy
    
    pause 2.0
    "Or is it ever?"

    jump credits

label charlie_route_8:

    $ save_name = "Ch. 8: Final Farewell"

    stop ambient
    stop music
    $ renpy.music.set_volume(0.55, delay=0.0, channel="music")
    $ renpy.music.set_volume(1.0, delay=0.0, channel="sound")
    $ renpy.music.set_volume(1.0, delay=0.0, channel="sound2")

    play music "/bgm/charlie_ending.mp3" fadein 1.0
    play sound "/meeting_charlie_5/grassy_steps.wav" volume 0.75 fadein 0.5

    scene bg blue_wonderland with fade

    "You proceed in the direction you saw Charlie retreat to, treading carefully to avoid stirring up a ruckus and alerting him."
    $ renpy.music.set_volume(0.3, delay=0.65, channel="sound")

    "After some sneaking about, you catch a vague glimpse of a familiar pointy-eared hood sticking out from behind a fluorescent bush."

    show bg blue_wonderland_dark
    show charlie neutral_hood
    with dissolve

    mc "(Charlie...!)"
    stop sound fadeout 2.0
    
    hide charlie with dissolve 

    $ renpy.music.set_volume(0.2, delay=0.5, channel="music")
    "Holding your breath, you tip-toe up to the bush and crouch down before it."

    mc "...{w=0.75}Charlie?"
 
    play sound "/charlie_route_8/bush_rustle.wav" volume 0.9 fadein 0.5
    "You speak gently, before reaching forward to rustle the bush just enough to get his attention."

    show charlie angry
    play sound "/charlie_route_8/cat_hiss.wav" volume 1.5
    play sound2 "/sfx/cartoon_surprised.mp3" fadein 1.0
    $ renpy.music.set_volume(0.00, delay=0.35, channel="music")
    with flash_charlie
    ch "!!!"
    
    "The figure behind the bush screeches in surprise, springing out from behind to land behind you with a hiss."
    hide charlie with dissolve
    
    play sound "/meeting_charlie_5/grassy_steps.wav" volume 0.75 fadein 0.2

    mc "Sorry!"

    $ renpy.music.set_volume(0.15, delay=4.0, channel="music")

    "Charlie's face softens upon recognizing you, retracting his defensive stance to curl up within himself."
    stop sound fadeout 0.5

    show charlie shy with dissolve

    ch "[player_name], I thought I told you to leave this place..."
    
    "You sigh. It's not as if you were given any reason to expect a different response, but a part of you had hoped regardless."
    $ renpy.music.set_volume(0.4, delay=1.5, channel="music")

    menu:
        "I couldn't just leave you here.": # sentimental, still trying to cope and reason
            $ renpy.music.set_volume(0.75, delay=1.5, channel="music")

            show charlie neutral_one_hand with dissolve 

            mc "I don't even know where I am or how I got here!"
            mc "Honestly, I'm getting more and more convinced that I really {i}have{/i} just lost it!"
            mc "But then I see you."
            mc "You're the only thing I know here, the only thing that makes sense."
            
            show charlie neutral with dissolve
            mc "And fine, maybe there's a lot I don't know about this world, but that's okay!"
            mc "Maybe we can discover it together."
            mc "You've always looked out for me in my world, maybe I can do the same for you here, too."

            "Charlie is silent for a moment, his eyes betraying a flash of conflict."
            pause 1.0

            show charlie shy with dissolve
            ch "I'm okay, [player_name], see?"
            ch "I can handle myself in this world."
            ch "But there's nothing in it for you to discover, {w}\nnothing that won't just hurt you in the end."

            mc "I don't get it."
            mc "You're here."
            mc "Against all odds, we're together again."
            mc "How could such a place hurt me?"
            mc "And even then, I'd never leave you in a place with dangers crawling about!"
            mc "So tough!"

            "You muster up a smile for him, hoping it's enough to convey some confidence over the tremble in your voice."

            mc "You're not getting rid of me that easy!"

            pass

        "Do you really hate me that much?": # desperate, heartbroken, goes over the edge emotionally
            $ charlie_bad_2 = True

            $ renpy.music.set_volume(0.0, delay=0.25, channel="music")
            play sound "/sfx/suspense_reaction.mp3"  
            show charlie neutral_one_hand with flash_charlie

            mc "Dammit, Charlie!"
            mc "I've been miserable for {i}months{/i} since that day!"
            mc "I know how impossible it seems, but the universe somehow bent all these rules to let us see each other again!"    
            mc "Can't you at least {i}pretend{/i} to be happy to see me?!\nLike you missed me even half as much as I missed you?"

            show charlie neutral with dissolve
            ch "I—"

            $ renpy.music.set_volume(0.5, delay=4.0, channel="music")
            ch "[player_name], of course I di—"

            mc "Well, it sure doesn't feel like it!"

            ch "..."

            show charlie shy with dissolve

            ch "[player_name]..."
            ch "I don't know what I can say to—"

            $ renpy.music.set_volume(0.75, delay=1.0, channel="music")
            mc "You don't have to say anything, Charlie!"
            mc "I didn't even know you could talk until today!"
            mc "I just need you to be here with me!"
            mc "Let me take care of you again!"
            mc "Let me be your [player_name] again..."
            
            "You stare down at your feet, fists balling up beside you in a last-ditch attempt to keep your emotions from boiling over."

            mc "I promise I can still take good care of you."
            mc "I always have, haven't I?"
            mc "I won't get in your way! I just..."
            mc "I can't leave you behind."

            pass

        "You totally disappeared on me earlier!": # inquiring more info, opening other doors that could potentially be detrimental.
            $ renpy.music.set_volume(0.75, delay=1.5, channel="music")
            
            mc "Where did you go, anyway?"
            mc "I don't remember you being very scared of princesses, but I guess I never had anything {i}poofy{/i} in my wardrobe."

            play sound "/dead_sprint_2/meow3.wav" fadein 0.5
            show charlie angry with dissolve
            "Charlie's face contorts with displeasure at the mention of the Princess, hissing vehemently."

            ch "You have to stay away from her, and anyone else like her in this place, [player_name]."

            mc "What— Why?"
            mc "She seemed pretty nice. Definitely the most hospitable one I've met in this place."

            ch "Don't fall for it!{w}\nAny of it!"

            mc "Huh? What are you talking about?"

            ch "They're trying to trick you."
            ch "This is why I told you to get out as soon as I saw you!"

            menu:
                "I can take care of myself.": # insisting that you can handle yourself, potentially detrimental
                    $ renpy.music.set_volume(0.3, delay=0.5, channel="music")
                    
                    show charlie neutral with dissolve 
                    mc "I appreciate the heads-up, okay?"
                    mc "It's been duly noted, I promise, but I can look out for myself."
                    mc "I like to think I'm still capable of judging who I can and can't trust, y'know."
                    
                    "Charlie shakes his head, his simmering frustration clearly getting close to boiling over."
                    show charlie angry with dissolve

                    $ renpy.music.set_volume(0.5, delay=4.0, channel="music")
                    ch "That's just the thing— you {i}can't{/i}."

                    mc "Excuse me?"

                    ch "It's their whole thing!{w}\nIt's this place's whole thing!"

                    show charlie shy with dissolve
                    $ renpy.music.set_volume(0.2, delay=2.0, channel="music")
                    ch "They'll have you believing all of it is fine and dandy so you'll let your guard down."

                    menu:
                        "You're being paranoid.": # dismissing Charlie's warnings about Wonderland
                            $ charlie_bad_2 = True

                            $ renpy.music.set_volume(0.75, delay=1.0, channel="music")

                            mc "Do you even hear yourself, Charles?"
                            mc "An evil princess and her evil henchmen or whatever here in {i}candyland{/i}?"
                            mc "No one would publish that children's book, it just sounds sort of deranged."

                            show charlie angry with dissolve 
                            ch "This isn't a joke, [player_name]!"

                            $ renpy.music.set_volume(0.15, delay=0.1, channel="music")
                            play sound "/sfx/suspense_reaction.mp3" volume 0.5

                            mc "IT ISN'T A JOKE TO ME!"
                            mc "Having you back is NOT a joke to me!"

                            show charlie neutral_one_hand with dissolve 
                            pause 1.0

                            show charlie neutral with dissolve 
                            mc "If anything, it's a blessing."
                            mc "This place allowed me to see you again."

                            $ renpy.music.set_volume(0.5, delay=0.5, channel="music")
                            mc "So you know what? They can send whatever they want at me!"
                            mc "Evil princesses, {w=0.5}eviller hags, {w=0.5}DRAGONS for all I care!"

                            mc "As long as I've got you with me, I know everything will be alright."

                            ch "..."

                            pass
                        
                        "That's why I have to stick with you!": # acknowledging Charlie's deeper knowledge
                            mc "Clearly you know more about this place, right?"
                            mc "All the more reason for me to stay by you, then!"
                            mc "I don't know how I got here, and I still don't see any exit signs."
                            mc "What I {i}do{/i} know, is that you're right here to look out for me."

                            show charlie neutral_one_hand with dissolve
                            mc "Just like you've always done."
                            mc "So {i}please{/i}, Charlie. Stay by my side here."
                            mc "Look out for me, and let me look out for you."
                            
                            pass

                "But I'm supposed to trust {i}you?{/i}": # aggressive option, doubting Charlie now too
                    $ charlie_bad_2 = True

                    show charlie neutral_one_hand
                    "You shake your head in disbelief, chuckling at his hypocrisy."

                    mc "What happened to giving the benefit of the doubt?"
                    mc "Because by that logic, am I really supposed to just take {i}your{/i} word for everything?"
                    mc "Y'know, since you've been telling me what to do since we got here."
                    mc "Which, by the way, is also on YOU for leading me here!"
                    
                    show charlie angry
                    ch "I {i}didn't{/i} lead you here!"
                    ch "How many times do I have to tell you—"

                    $ renpy.music.set_volume(0.9, delay=1.5, channel="music")
                    show charlie neutral_one_hand
                    mc "How many times do I have to tell {i}you{/i} that I'm not leaving without you!"

                    show charlie neutral with dissolve
                    "Charlie's brows furrow as he mutters under his breath."

                    $ renpy.music.set_volume(0.25, delay=0.75, channel="music")
                    ch "{i}She really doesn't listen...{/i}"
                    

                    pass


                "Can you please give me some details for once?": # realistic crashout, girlie is already overwhelmed needs context!
                    mc "You keep telling me to do this, not to do that,\nbut you never tell me {i}why{/i}!"
                    mc "\"You don't belong here\" doesn't give me much to work with, y'know!"
                    mc "Been there, heard that!"

                    show charlie neutral with dissolve
                    ch "[player_name]..."

                    mc "So if you could just {i}tell{/i} me what you're trying to protect me from!"
            
                    ch "..."

                    show charlie neutral_one_hand with dissolve
                    ch "It's hard to explain."

                    mc "Oh, here we go—"

                    ch "No, really."
                    
                    show charlie shy with dissolve
                    ch "We don't have that kind of time."
                    ch "The longer you stay in a world that's not your own, the more dangerous it gets for you."

                    mc "..."
                    mc "But {i}you're{/i} here, Charlie."
                    mc "I can't just let you go."

                    pass

    show charlie neutral_one_hand with dissolve 

    ch "[player_name]..."

    stop music fadeout 5.0
    ch "You don't need to worry about me, I promise."
    ch "Please worry about yourself first— You need to get out of here."
    ch "I'll be fine."

    "You can only blink at him."
    mc "(It's like my words went in one ear, out the other...)"

    mc "We {i}just{/i} met again. Can't we just explore this place a little more?"
    mc "It’s so much better than being back home, don't you think?"
    mc "Even if I do have to go back no matter what, surely a few more minutes with you isn't gonna hurt."

    show charlie neutral with dissolve 
    "Charlie shakes his head, clearly growing tired of arguing."

    ch "No, [player_name]. There's no time for that."

    mc "(Not even a few minutes?)"

    "You frown, unsure of what you could possibly say to get through to him."

    mc "(Does he want me to go away that badly?)"

    mc "Come on, Charlie... I just got here."
    mc "It’s the first time the world has felt so bright in ages!"

    show charlie angry with dissolve 

    ch "Snap out of it, [player_name]."
    ch "You’re not supposed to be here, this isn’t a place for you."

    play sound "/sfx/suspense_reaction.mp3" 
    show charlie neutral with flash_charlie
    mc "STOP SAYING THAT!"
    "You finally lose your cool, snapping at Charlie as your heart breaks in two."

    mc "I don't know how I got here, but YOU'RE here, and that's all I really care about!"
    
    $ renpy.music.set_volume(1.0, delay=0, channel="music")
    play music "/bgm/charlie_end_song_1.mp3" fadein 2.0

    "The tears flow down your face in full-force now, beyond your control."

    mc "I’ve been so lonely without you, Charlie. So lonely, it feels like I could drown in it some days."
    mc "Then I get this miracle of an opportunity to have you back, and the moment I see you?"

    play sound "/meeting_charlie_5/grassy_steps.wav" 
    "You take a step back, lips quivering as you try to get out your next words."
    stop sound fadeout 0.5

    mc "All you do is try to push me away."

    $ renpy.music.set_volume(0.4, delay=0.5, channel="music")
    mc "(I don't get it.)"
    mc "(I really don't get it.)"

    show charlie shy with dissolve 
    ch "Oh [player_name]…"
    ch "{w=1.0}I’m sorry I left you."
    ch "But this isn't your home, you know that. {w}\nIt can't be."

    "Your vision blurs as hot tears streak down your face."

    $ renpy.music.set_volume(0.3, delay=0.3, channel="music")
    mc "Do you still remember when I first found you in that alleyway?"

    show charlie neutral with dissolve 
    mc "You were hurt, and just a little kitten back then."
    mc "I loved watching you slowly get comfortable and grow up with me, even if your version of happy means I can't have ceramic decorations anymore."
    
    "Despite how sore your face has gotten from crying, you can't help but smile at the memory."

    mc "I miss having you around, Charlie. {w}\nI just want to be with you again..."
    mc "Is it really too much to ask?"

    $ renpy.music.set_volume(0.75, delay=1.5, channel="music")
    show charlie neutral_one_hand with dissolve 
    "Charlie reaches out and puts one clawed hand on your shoulder."
    "You look up at him and see your own heartbreak reflected in his eye."

    ch "I’m sorry [player_name], I truly am."
    ch "I miss you every day. But..."
    
    "He averts his gaze for a moment, as if looking into your eyes would hold back the words he must say."

    ch "We can’t be together anymore, I think you know that."
    ch "...{w=1.5}It's time to let me go."

    $ renpy.music.set_volume(0.0, delay=1.0, channel="music")
    "You shake your head, eyes shut tight as you sob harder."
    
    mc "How could I let go just like that? Everything reminds me of you!" 
    mc "I can't stop thinking about whether there was {i}anything{/i} I could've done differently to buy us some more time!"

    pause 1.0
    ch "No, [player_name]." 

    $ renpy.music.set_volume(1.0, delay=4, channel="music")
    pause 1.0
    show charlie smile_one_hand with dissolve 
    pause 0.5
    ch "You did so much for me already, never forget that." 
    ch "You gave me my name, and my home. {w}\nYou took care of me until the very end."

    show charlie neutral_one_hand with dissolve
    pause 0.85
    ch "I'm just sorry I couldn't stay with you for a little longer."

    "You shake your head frantically, looking up to see the guilt in his face."

    mc "You have nothing to apologize for."
    
    pause 1.0
    mc "Especially now that we're here!"

    pause 0.5
    show bg blue_wonderland with dissolve 

    mc "This place seems so nice!\nI can be with you all the time, and won't even have to leave you alone just to go to work."
    mc "I can introduce you to the others I met!"
    mc "I never got the chance to introduce you to Teddy before, but now you two can meet!"

    show charlie neutral with dissolve 
    ch "[player_name], that’s not true."
    ch "This place is not paradise; it’s not real."

    pause 1.5

    show bg blue_wonderland_twisted_dark with dissolve 
    ch "You’re meant to be in the real world, living a real life.{w}\nThis place can't give you that."

    "You don't want to agree with him, but find yourself growing too exhausted to think up a rebuttal."

    mc "I still don't know how I even got here, let alone how to get out."
    mc "Can I really not just stay with you?"
    mc "I don’t know how to live life without you— without my only friend."
    mc "I don't have anyone, or anything to go back to there, Charlie."
    mc "Can't we just build a new life here, together?"

    pause 2.0
    
    ch "...That sounds beautiful, [player_name]. {w=0.85}I wish it were possible." 
    ch "But it's not."

    show charlie neutral_one_hand with dissolve 
    ch "I wish things were different, that I could be with you again, too."
    ch "But it was my time."

    "You try to take a breath, feeling a sharp pang in your chest that nearly sends you back to the floor."

    mc "I know. I’m just... {w=0.75}so lost!"
    mc "How am I supposed to feel anything else after losing you?"
    mc "Time has done nothing for me, but make the wounds sting more."

    show charlie neutral with dissolve 
    "Charlie's face falls at that confession, his eyes now mournful."

    ch "I don't know myself, [player_name]. I wish I had an answer for you, but that may be the one thing I can't help you with."
    ch "But you don’t have to figure it out right away."
    ch "It’s okay to be sad and grieve."

    show charlie smile_one_hand with dissolve 
    ch "As long as eventually... you allow yourself to move forward, and take me with you in {i}here{/i}."

    "Charlie moves his hand gently above your heart."
    "You can see the tears welling up in his eye, and the sight makes it hard to breathe all over again."

    mc "I just want more time with you... {w}It feels like we never got to say goodbye."

    show charlie smile with dissolve 
    ch "Oh, [player_name]."
    ch "I’m so grateful that you found me that day when I was a kitten. I wish I could've told you that directly, in the real world."
    ch "You were the light in my life. {w}\nYou gave me a whole new life full of love, and I'll never, ever forget that."
    ch "I only hope that one day, you can allow your own life the same love you brought into mine."

    show charlie neutral with dissolve 
    mc "Living is so hard, Charlie."
    mc "Look at me, I'm pathetic."

    pause 1.0

    hide charlie 
    show overlay
    with dissolve

    "Charlie shakes his head, bringing his forehead to yours and his voice down to a mere whisper."

    ch "Don’t say that about yourself."
    ch "You were my world, [player_name]..."

    pause 1.0

    ch "...but {i}your{/i} world doesn’t end with me."

    pause 1.0

    hide overlay
    show bg blue_wonderland 
    with dissolve
    "You take in the warmth for another moment, trying to memorize the way it fills the cold emptiness you've felt every day since Charlie's passing."

    $ renpy.music.set_volume(0.25, delay=0.5, channel="music")

    play sound "/charlie_route_8/hug.wav" volume 1.75
    show charlie neutral_hood with flash_charlie

    ch "...!"
    
    "Before you can even finish the thought, you wrap Charlie in a full-on embrace, crying right into his cloak."

    mc "I miss you, Charlie!"

    pause 1.5

    $ renpy.music.set_volume(1.0, delay=1.5, channel="music")

    show charlie smile_one_hand with dissolve
    ch "...I miss you too, [player_name]."
    ch "But it's time. It's not safe here anymore."

    play sound "/dead_sprint_2/meow1.wav" fadein 0.3
    "You pull back to meet Charlie's warm gaze."

    mc "What about you...? What's gonna happen to you if I disappear?"
    
    show charlie smile with dissolve 

    "The corners of his eyes crinkle as he lets out one last shaky breath."

    ch "Don't worry about me, [player_name]."
    ch "I'll be alright here, as long as you keep me with you in your heart."
    ch "You've done an amazing job taking care of me, so now it's time to take care of yourself, too."

    show bg blue_wonderland_dark with dissolve
    $ renpy.music.set_volume(0.35, delay=1.5, channel="music")

    mc "{w=1.5}(It's really goodbye, isn't it?)"
    mc "I don't know how I'm gonna do this, Charlie."

    ch "You're already doing great, [player_name], I know it."
    ch "Just know I'm always watching over you, even if you can't see me."

    $ renpy.music.set_volume(1.0, delay=2.5, channel="music")
    play ambient "/charlie_route_8/cracking.wav" volume 0.2 fadein 1.0 loop

    pause 0.5

    show bg blue_wonderland_twisted_dark with dissolve 

    "You feel a crackle in the air,{w}\nthen another,{w}\nand another."
    
    hide charlie with dissolve 
    "Charlie slowly begins to pull away from you as your senses start tingling with sparks."

    play sound "/sfx/chime_glimmer.mp3"
    stop ambient fadeout 0.5

    show bg blue_wonderland_broken with flash_charlie
    mc "W-WAIT!"

    play sound2 "/charlie_route_8/grab.wav"
    
    "You grab hold of Charlie, holding him back as if he'd disappear the moment you let go."
    show charlie grab with dissolve

    if charlie_bad_1 and charlie_bad_2:
        menu:
            "Don't let go.":
                stop music fadeout 2.0
                pause 1.0
                jump charlie_bad_9

    elif charlie_bad_1 or charlie_bad_2:
        menu:
            "Say one last goodbye.":
                stop music fadeout 2.0
                pause 1.0
                jump charlie_good_9

            "Don't let go.":
                stop music fadeout 2.0
                pause 1.0
                jump charlie_bad_9
        
    else:
        menu:
            "Say one last goodbye":
                stop music fadeout 2.0
                pause 1.0
                jump charlie_good_9

label charlie_good_9:

    $ save_name = "Epilogue: Don't Forget Me Come Daybreak"

    scene bg blue_wonderland_dark with dissolve
    ch "Huh?"

    play music "/bgm/charlie_end_song_2_good.mp3" fadein 2.5

    show charlie neutral_one_hand with dissolve
    
    "Charlie turns around to face you once more, wearing an expression of equal parts concern and confusion."

    "You force yourself to meet his gaze through your tear-blurred eyes, steeling yourself one last time with a shaky inhale."

    menu: 
        "Goodbye, Charlie.":
            pass
    
    mc "{w=1.5}I'll never, ever forget you."

    $ renpy.music.set_volume(0.65, delay=0.4, channel="music")
    play sound "/sfx/chime_glimmer.mp3"
    ch "...!"

    pause 0.75

    play ambient "/sfx/final_shimmer.mp3" fadein 1.0 loop
    $ renpy.music.set_volume(0.4, delay=0.5, channel="music")

    show charlie smile with dissolve
    "Charlie looks taken aback for a second, before the worry on his face melts completely."

    ch "{w=0.5}...Heh."
    ch "You better not."

    $ renpy.music.set_volume(1.5, delay=0.75, channel="ambient")

    "He turns to face you as colourful sparks shimmer and sizzle around you, dimming the bright lights of this once-vibrant world."

    scene shot charlie_fade with fade
    $ renpy.music.set_volume(2.5, delay=0.5, channel="ambient")

    ch "Goodbye, [player_name]."

    play sound "/ambient/whoosh_ambient.mp3" fadein 1.0 loop
    "You feel a force pulling the two of you apart."

    $ renpy.music.set_volume(1, delay=1.0, channel="music")
    "You take in the sight of Charlie's reassuring smile one last time as he begins to disintegrate into sparkles."
    
    stop ambient fadeout 2.0
    $ renpy.music.set_volume(1.2, delay=0.5, channel="sound")

    show overlay with dissolve
    "You look down at your hands, which have begun to do the same as the world around you dims completely."

    "Until..."

    play sound "mirror_break.wav" volume 1.5 fadein 0.25
    stop music fadeout 0.1

    show black with flash

    "It shatters into complete darkness."
    pause 0.5 

    "You are left with nothing but a stunning, weightless silence—"

    pause 1.0

    hide black
    show shot ending_transition
    with dissolve

    play ambient "/ambient/portal.mp3" fadein 0.5
    "—until a bright light calls out to you from a distance, sending colourful stars soaring around you."

    play sound "/sfx/whoosh4.mp3"

    "Somehow, even in the darkness,"
    "it still feels like magic."

    play sound2 "/sfx/whoosh3.mp3" volume 1.3
    stop ambient 
    stop sound fadeout 1.0
    scene black with flash

    pause 2.5
    
    $ renpy.music.set_volume(1, delay=0.0, channel="sound")

    play sound "/morning_rush_1/phone_vibrate.wav" loop volume 0.5
    play sound2 "/morning_rush_1/phone_alarm.wav" loop volume 1.0

    "You feel a warmth on one side of your face as you're greeted by an unwelcome ringing in your ears."
    "That was not a good sleep, was it?"

    show shot gwen_asleep with dissolve 
    "You open your eyes just to immediately close them upon taking in the sunlight."

    $ renpy.music.set_volume(0.5, delay=0.5, channel="sound")
    $ renpy.music.set_volume(0.5, delay=0.5, channel="sound2")

    "You simply lay there for some time while your alarm continues its assault on your ears."
    pause 1.0
    
    show shot gwen_awake with dissolve
    "It isn't until you open them back up to stare at the ceiling that you realize the tears rolling down your face, dampening your pillow."

    show shot gwen_asleep with dissolve
    "Though you could probably lie here until the earth reclaims you, a voice you can't quite place beckons you to rise and shine."
    "You attribute it to lingering traces of a bad dream, or perhaps a sleepy hallucination."
    
    play sound3 "/morning_rush_1/blanket_shuffling2.wav"
    "Either way, you heave yourself up with a sigh."

    stop sound3 fadeout 3.0

    show bg ending_bedroom with dissolve

    stop sound fadeout 0.2
    stop sound2

    "You finally turn to the side, silencing the phone vibrating frantically on your nightstand."

    "Your expression drops as you notice the picture frame that had fallen flat down on its face."

    play music "/bgm/charlie_epilogue_good.mp3" fadein 2.5

    show bg ending_bedroom_dark with dissolve
    
    pause 2.0

    mc "Oh, Charlie..."

    "You stand it back up to see a picture of you and Charlie from last year, gently caressing the edge of the frame with your thumb as tears prick at your eyelashes once more."
    
    $ renpy.music.set_volume(0.5, delay=0.5, channel="music")
    
    mc "(You'd be so disappointed to see our place like this, huh...?)"
    mc "(I'm sorry for letting you down, buddy.)"

    show bg ending_bedroom with dissolve

    "Ready to face the music, you turn to the rest of your room and grimace at the sight of it."
    
    $ renpy.music.set_volume(0.35, delay=0.5, channel="music")

    mc "(Well, it's not as if I can leave it like this forever.)"

    play sound "/meeting_charlie_5/soft_steps.wav"

    "You walk carefully to the other side of your room, where glass is scattered across the floor around your mirror."

    play sound2 "/charlie_good_9/mirror_shards.wav" 

    mc "(Ugh, something must've fallen off the shelf and hit it while I was asleep.)"

    "You stare blankly at the sight, catching a glimpse of yourself in the remaining shards."
    "A crack travels across your overgrown blonde."

    mc "(I {i}have{/i} been meaning to cut my hair for a while...)"
    
    "You pick up one of the mirror's shards off of the ground,"

    pause 3.0
    play sound "/charlie_good_9/snip.wav" volume 5.0

    pause 1.0
    show mc haircut with flash_princess
    "and slice off the blonde ends of your hair."

    pause 1.0
    hide mc with dissolve
    
    mc "(I guess as far as chores go, that one was the most overdue.)"

    hide bg
    hide shot
    show black
    with dissolve 

    $ renpy.music.set_volume(1, delay=2.0, channel="music")

    "You retreat to the kitchen to grab a bin for the rest of the shards and hair on the floor."

    play sound "/sfx/chime_glimmer.mp3" fadein 0.2
    show shot cat_food with dissolve 
    "Instead, your foot nudges Charlie's old food bowl."
    
    mc "(Oh.)"
    mc "{w=1.0}Second-most overdue, then..."

    "You crouch down by the bowl, taking a deep breath at the sight of Charlie's name before picking it up for the first time this year."

    show shot cat_food_empty with dissolve
    play sound "/morning_rush_1/rummaging1.wav"

    pause 2.5
    stop sound fadeout 1.0

    show shot no_picture with dissolve
    "After putting the bowl away, your eyes land on the empty spot by the windowsill."
    
    $ renpy.music.set_volume(0.25, delay=0.75, channel="music")
    "Time seems to slow as your brain registers the empty space currently occupied by nothing other than sunlight sneaking in through the blinds."
    "You've wiped away the tears by now, but it still feels wrong to see that spot unoccupied."

    pause 1.0
    play sound "/morning_rush_1/running_inside.wav" fadein 1.5 loop
    pause 0.5

    show bg ending_bedroom with fade 
    
    pause 0.5
    $ renpy.music.set_volume(0.0, delay=0.2, channel="sound")

    pause 1.0

    play sound2 "/charlie_good_9/wood_grab.wav"

    pause 1.0

    mc "(C'mere, Charlie...)"
    $ renpy.music.set_volume(0.2, delay=0.2, channel="sound")

    pause 1.5
    stop sound fadeout 1.0

    hide bg
    pause 2.0

    $ renpy.music.set_volume(1.0, delay=1.5, channel="music")

    show shot picture 
    with fade
    pause 1.5

    mc "There ya go, buddy."
    mc "...Your favourite spot."

    "You stare at the sunlit picture for a moment, a bittersweet ache washing over you."
    "With a shaky smile, you lean over and place a soft kiss atop the view of your happiest day, before leaving it where it belongs."

    pause 2.5

    scene bg end_frame_nocrack with fade 
    pause 0.5
    show charlie_good_ending at ending_text_pos with dissolve 
    pause 1.5
    
    stop music fadeout 0.3
    play sound "mirror_break.wav" fadein 0.2
    stop ambient 
    show ending_screen 
    with flash_charlie
    
    pause 2.0
    "Or is it ever?"

    jump credits

label charlie_bad_9:

    $ save_name = "Epilogue: Trapped in Tomorrow"

    scene bg blue_wonderland_twisted_dark with dissolve
    pause 1.0

    play sound "/sfx/suspense_reaction.mp3"
    show overlay   
    show charlie grab 
    with flash_charlie
    ch "Huh?"

    play music "/bgm/charlie_end_song_2_bad.mp3" fadein 4.0

    ch "[player_name], what are you doing?"

    "You bite your lip, heart aching at the sudden fear in Charlie's voice."
    "But the longer you look at him... the harder it becomes to let go."
    "{w=0.75}So you don't."

    hide bg 
    hide charlie
    show black
    with dissolve
    "You tighten your grip on his clothes, closing your eyes to avoid his gaze."

    mc "No."

    pause 0.75
    
    ch "...{w=0.5}What do you mean \"no\"?"

    mc "I mean,{w}\nI'm not letting go of you!"
    mc "Not again!"

    pause 0.5

    $ renpy.music.set_volume(0.3, delay=0.25, channel="music")
    play sound "/sfx/suspense_reaction.mp3" fadein 0.2
    show charlie angry
    with flash_charlie
    ch "Are you serious?!"

    scene bg blue_wonderland_twisted_dark
    show charlie angry
    with dissolve
    ch "We're running out of time, [player_name]!"
    ch "You'll get stuck here!"

    "You open your eyes, gritting your teeth for one final attempt to plead with him."
    "Even behind the blurriness of your tears, Charlie looks angry."
    
    $ renpy.music.set_volume(0.85, delay=0.5, channel="music")
    mc "I don't {i}care{/i} if I get stuck here!"

    ch "You don't know what you're talking about, [player_name]!"
    ch "The longer you stay here, the more it'll hurt."
    ch "The longer you succumb to its illusions, the harder it'll be to break out of them!"

    show charlie neutral
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    mc "What if I don't wanna break out of them, huh?!"

    "Charlie is stunned silent."
    pause 0.75

    ch "[player_name]...{w=0.85}\nDon't say that..."

    "You laugh wryly in response, shaking your head."

    mc "You really don't see it, do you, Charlie?" 
    mc "I'm MISERABLE."
    mc "I hate my life!"
    mc "I hate myself!"
    mc "I hate waking up,{w}\nand going to my dead-end job,{w}\nand coming home to {i}nothing{/i} and {i}nobody{/i}!"
    
    $ renpy.music.set_volume(0.15, delay=1.2, channel="music")
    
    mc "{w=1}I have nothing left, Charlie."

    ch "You can't mean that..."

    play sound "mirror_break.wav" fadein 0.4
    play ambient "/ambient/whoosh_ambient.mp3" fadein 0.8 loop
    scene bg blue_wonderland_broken with flash
    mc "But I do!"

    "You feel your sanity slipping as you cackle at your deceased best friend, tears streaming down your face as cracks begin to form in the once-vibrant world around you."

    mc "I don't wanna go back, Charlie!"
    mc "I don't care where this place is, it's better than whatever's waiting for me back home!"

    $ renpy.music.set_volume(0.07, delay=0.5, channel="music")
    $ renpy.music.set_volume(0.8, delay=1.2, channel="ambient")
    show charlie shy with dissolve
    ch "[player_name], I need you to breathe."
    ch "Take a second to calm down, okay?"
    ch "Oh, I know it's been so hard."
    ch "I'm sorry—"

    stop ambient
    play sound "/sfx/comedic_jumpscare.mp3" fadein 0.3
    $ renpy.music.set_volume(0.0, delay=0, channel="music")

    show charlie shy 
    show overlay with flash
    mc "No, you're not!"

    pause 0.5
    scene bg blue_wonderland_broken
    show overlay
    show charlie neutral 
    with dissolve 
    ch "{w=0.75}[player_name]..."

    show bg blue_wonderland_broken_dark
    show charlie neutral_one_hand 
    play sound "mirror_break.wav" fadein 0.
    with flash_charlie
    mc "If you really were sorry, you wouldn't LEAVE ME AGAIN!"
    ch "...!"

    pause 1.5
    $ renpy.music.set_volume(0.5, delay=2.5, channel="music")

    "The only thing you can think about is how genuinely hysterical you must look right now."
    "You can only feel desperation, and sheer anguish, as Charlie looks back at you with one big, shiny, heartbroken eye."

    mc "{w=0.75}Don't make me leave, Charlie."
    mc "Don't push me away."
    mc "We can be best friends again, and start a new life here!"

    "You can feel your teeth chattering and your hands shaking as you stare at him expectantly."

    show charlie neutral with dissolve
    pause 1.5

    scene black
    hide bg
    show charlie neutral
    with dissolve

    $ renpy.music.set_volume(0.01, delay=1.0, channel="music")

    ch "..."
    ch "(There's really no getting through to you, is there?)"

    "Charlie pries his gaze away from yours, shutting his remaining eye tightly as he turns away for a moment, lips trembling."

    ch "(I can't let you stay here, [player_name].)"
    ch "(I can't be the reason you ruin your life in this place...)"
    ch "(I'm sorry.)"
    ch "{w=1.0}(...{i}I'm so sorry{/i}.)"

    pause 1.5

    mc "...Charlie?"
    pause 2.0

    play sound "/morning_rush_1/deep_breath.wav" volume 1.4

    pause 2.5
    
    $ renpy.music.set_volume(1.0, delay=1.0, channel="music")
    play sound2 "/morning_rush_1/goofy_suspense_lol.wav" fadein 0.5
    play sound3 "/charlie_route_8/hug.wav" volume 5.0
    show shot charlie_jumpscare with flash_charlie
    mc "...!"
    stop sound2 fadeout 1.5
    stop sound3 fadeout 0.5

    "Charlie whips around, catching you off-guard and grabbing your shoulders."

    ch "I didn't wanna be the bad guy here, [player_name], but if you want me to say it—"
    ch "FINE, I'll say it!"

    mc "Charlie..."

    ch "I keep telling you to go because I {i}DON'T WANT YOU HERE{/i}."

    "He may as well have pulled the earth out from under you."
    "You're rendered utterly speechless."

    ch "It's YOUR fault that I died!"
    ch "Why couldn't you have taken better care of me, [player_name]?"
    ch "We could've had more time together if you just saw the signs earlier!"

    mc "Ch-Charlie, {w=0.5}I did everything I could!"
    
    play sound "/charlie_route_8/cat_hiss.wav" volume 2.0
    ch "Well {i}clearly{/i} it wasn't good enough, was it?"

    "He hisses in your face, tears beginning to flow down his face."

    ch "I still wound up here, didn't I?"
    ch "And even then, I still can't catch a break from you!"

    "You feel your heart shatter with his every word."

    ch "I thought I could scare you off,{w}\npush you away far enough that you'd just {b}stay away{/b},"
    ch "but NO!"
    ch "You just can't listen to anyone else, can you?"

    pause 0.75
    "You let out one shuddering breath as your tears continue to fall silently."

    ch "So here's me spelling it out for you, [player_name]:"
    ch "LEAVE.{w=0.75} \nME.{w=0.75} \n{b}ALONE.{/b}"

    pause 2.0
    hide shot
    hide charlie
    show black
    with dissolve
    
    $ renpy.music.set_volume(0.25, delay=2.0, channel="music")
    "You start to feel dizzy under his grip and the weight of his words."

    "You don't even have enough energy left to process the shock, let alone move away—it's like you've been left limbless."

    play sound "/meeting_charlie_5/slump_pavement.wav"
    "Luckily, Charlie lets go of you, letting you fall and turning his back on you without a second glance."

    show charlie shy with dissolve

    $ renpy.music.set_volume(0.01, delay=2.5, channel="music")
    ch "{w=1.5}(I'm so, so sorry, [player_name].)"
    ch "(I hope you'll find it in your heart to forgive me, someday.)"

    hide charlie with dissolve
    play ambient "/ambient/whoosh_ambient.mp3" fadein 1.0 loop
    ch "{w=1.0}(...In the real world.)"
    $ renpy.music.set_volume(0.8, delay=2.5, channel="music")
    pause 1.0

    $ renpy.music.set_volume(0.75, delay=1.5, channel="ambient")
    show bg blue_wonderland_broken with dissolve
    pause 0.75
    show bg blue_wonderland_broken_dark with dissolve
    pause 0.5
    "You feel colour around you begin to drain, fading out into a vast nothing as the cracks grow and expand."
    
    $ renpy.music.set_volume(1.0, delay=1.5, channel="ambient")
    "It continues until you're left in a vast expanse of nothing, save for the world's fragments in stars now whirling around you."
    show shot ending_transition with dissolve
    pause 1.0

    $ renpy.music.set_volume(1.0, delay=0.5, channel="music")
    "Until you lose even that."

    stop ambient fadeout 0.1
    play sound "/sfx/whoosh2.mp3" volume 2.5
    hide shot 
    hide bg
    with flash

    "Leaving you with nothing, and nobody, but—"

    stop music fadeout 3.5
    pause 3.5 

    play sound "/morning_rush_1/phone_vibrate.wav" loop volume 0.5
    play sound2 "/morning_rush_1/phone_alarm.wav" loop volume 1.5

    play sound3 "/sfx/suspense_reaction.mp3" fadein 0.4
    scene bg ending_bedroom_dark with flash
    
    mc "GAH!"

    show bg ending_bedroom with dissolve
    "Morning light greets you as your alarm continues its unwelcome assault on your ears."

    play sound3 "/morning_rush_1/blanket_shuffling1.wav" 

    mc "(God, that had to have been the worst sleep I've had in ages.)"

    "A low, {i}low{/i} bar."

    stop sound3 fadeout 1.0
    
    show shot gwen_asleep with dissolve 
    "Yet, you find yourself more weary than usual."
    "One glance at your room was all it took to decide that the bed was the better option."

    scene black
    hide shot
    hide bg
    with dissolve
    "So you simply lay there for a while longer."

    $ renpy.music.set_volume(0.5, delay=1.5, channel="sound2")
    "Long enough that the alarm begins to fade into background noise."

    $ renpy.music.set_volume(0.3, delay=1.0, channel="sound")
    $ renpy.music.set_volume(0.3, delay=1.0, channel="sound2")
    "Long enough for your body to look away from the fatigue until it forgets about it."

    $ renpy.music.set_volume(0.05, delay=1.0, channel="sound2")
    "Long enough that... you don't feel it anymore."

    "The loneliness,{w}\nthe disappointment, {w}\nthe crippling devastation of waking up to another day."
    pause 1.0
    $ renpy.music.set_volume(0.01, delay=0.0, channel="sound3")
    "As long as it takes."

    pause 2.5
    
    scene bg end_frame_nocrack with fade 
    pause 0.5
    show charlie_bad_ending at ending_text_pos with dissolve 
    pause 1.5
    
    stop music fadeout 0.3
    stop sound2 
    play sound "mirror_break.wav" fadein 0.2 
    show ending_screen 
    with flash_charlie
    
    pause 2.0
    "Or is it ever?"

    jump credits

label credits:
    $ renpy.music.set_volume(1, delay=0.0, channel="music")
    $ quick_menu = False
    window hide

    scene black
    show menu_screen at hflip with fade
    play music "/bgm/ending_roll.mp3"

    show screen credits_window                    
    $ renpy.pause(credits_speed, hard=True)
    hide screen credits_window

    show thanks at thanks_pos with dissolve
    $ renpy.pause(11.0, hard=True)
    hide thanks with dissolve

    stop music fadeout 2.0                        
    $ renpy.full_restart()

