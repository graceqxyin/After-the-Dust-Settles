# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define d = Character("Young Dylan", what_slow_cps=50, who_color="#f4c67d")
define s = Character("Young Sammy", what_slow_cps=50, who_color="#ecfad2")
define ss = Character("Sammy", what_slow_cps=50, who_color="#97c541")
define sd = Character("yOuNG SamMY", what_slow_cps=50, who_color="#645c3f", what_font="fonts/Lacquer-Regular.ttf", what_size=50, who_font="fonts/Lacquer-Regular.ttf", who_size=60, what_color="#a8a591ff")
define cj = Character("Captain Jaehrim", what_slow_cps=50, who_color="#aba3f5")
define j = Character("Jaehrim", what_slow_cps=50, who_color="#aba3f5")
define jj = Character("Young Jaehrim", what_slow_cps=50, who_color="#aba3f5")
define e = Character("Ellis", what_slow_cps=50, who_color="#d0eeff")
define q = Character("???", what_slow_cps=50, who_color="#345cc9")

image bg sammyglitch:
    At("bg sammydying1")
    pause 0.3
    At("bg sammydying2")
    pause 0.08
    At("bg sammymutilated1")
    pause 0.4
    At("bg sammydying2")
    pause 0.08
    At("bg sammydying1")
    pause 2
    At("bg sammydying2")
    pause 0.08
    At("bg sammymutilated1")
    pause 2
    At("bg sammydying2")
    pause 0.18
    At("bg sammymutilated1")

image bg sammyrot:
    At("bg sammyrot1")
    pause 4
    At("bg sammyrot2")
    pause 0.18
    At("bg sammyrot1")
    pause 2
    At("bg sammyrot2")
    pause 0.18
    At("bg sammyrot1")
    pause 8
    At("bg sammyrot2")
    pause 0.18
    repeat

image jaeh tired:
    zoom 0.80
    At("jaehrim")
    yalign 0.98
    xalign 0.05
    xzoom -1.0
screen jaehtired:
    modal False
    zorder 101
    image "jaeh tired"

image jaeh young:
    zoom 0.80
    At("jaehrim2")
    yalign 0.98
    xalign 0.05
    xzoom -1.0
screen jaehyoung:
    modal False
    zorder 101
    image "jaeh young"

image sammy young:
    zoom 0.80
    At("sammy")
    yalign 0.98
    xalign 0.95
screen sammyyoung:
    modal False
    zorder 101
    image "sammy young"

image sammy demented:
    zoom 0.80
    At("sammy2")
    yalign 0.98
    xalign 0.95
    ease 0.1 yoffset 2
    ease 0.1 xoffset 1
    pause 0.1
    ease 0.1 yoffset -3
    ease 0.1 xoffset 1
    pause 0.1
    ease 0.1 yoffset 3
    ease 0.1 xoffset -3
    pause 0.1
    ease 0.1 yoffset -2
    ease 0.1 xoffset 1
    repeat
screen sammydemented:
    modal False
    zorder 101
    image "sammy demented"

image dylan young:
    zoom 0.80
    At("dylan")
    yalign 0.98
    xalign 0.95
screen dylanyoung:
    modal False
    zorder 101
    image "dylan young"

image ellis normal:
    zoom 0.80
    At("ellis")
    yalign 0.98
    xalign 0.95
screen ellisnormal:
    modal False
    zorder 101
    image "ellis normal"

image sick:
    blend 'multiply'
    zoom 4
    alpha 0.2
    At("sick1")
    pause 2
    At("sick2")
    pause 3
    At("sick3")
    pause 2
    At("sick1")
    pause 3
    At("sick2")
    pause 2
    At("sick3")
    pause 3
    repeat

image sicka:
    blend 'add'
    zoom 4
    alpha 0.2
    At("sick1")
    pause 2
    At("sick2")
    pause 3
    At("sick3")
    pause 2
    At("sick1")
    pause 3
    At("sick2")
    pause 2
    At("sick3")
    pause 3
    repeat

screen sickaf:
    image "sick"

screen sickaa:
    image "sicka"

image black:
    At("bg black")
    yalign 0.5
    xalign 0.5
    zoom 3
    blend 'multiply'
    alpha 0.86
    pause 0.25
    At("bg black")
    alpha 0.84
    pause 0.19
    At("bg black")
    alpha 0.75
    pause 0.11
    At("bg black")
    alpha 0.79
    pause 0.1
    At("bg black")
    alpha 0.82
    pause 0.13
    At("bg black")
    alpha 0.87
    pause 0.25
    At("bg black")
    alpha 0.85
    pause 0.13
    At("bg black")
    alpha 0.88
    pause 0.1
    At("bg black")
    alpha 0.86
    pause 0.5
    At("bg black")
    alpha 0.84
    pause 0.19
    At("bg black")
    alpha 0.94
    pause 0.1
    At("bg black")
    alpha 0.90
    pause 0.2
    At("bg black")
    alpha 0.79
    pause 0.1
    At("bg black")
    alpha 0.94
    pause 0.1
    At("bg black")
    alpha 0.90
    pause 0.2
    At("bg black")
    alpha 0.84
    pause 0.13
    repeat


screen ellis_flicker:
    
        image "black"

        #"ungrateful.... traitor.... die with us.... your promise....what can the living sacrifice for the dead other than their life... kill yourself.... "
        #"protect ellis.... at all costs.... you scum... honor us... honor our forfeit lives... give your life in return..."
        #"Human strength won't win this war alone... we will never be able to be free from these walls..."
        #"It was for a good cause... stop saying this..."

transform tspmo:
        on hover:
            ease 0.1 yoffset 3
        on idle:
            ease 0.4 yoffset -3

#i ahte ranpey
default button_clicked = False
default birds_shot = 0

screen button:
    modal True
    zorder 100
    text "Text will proceed automatically. \"SHOOT\" birds to continue text."
    text "Birds shot: [birds_shot]":
        yalign 0.05
        xalign 0.05

    imagebutton:
        yalign 0.9
        xalign 0.75
        if button_clicked:
            idle "button_clicked.png"
            sensitive False
        else:
            sensitive True
            idle "button_idle.png"
            hover "button_hover.png"
            at tspmo
            action [Play("sound", "sfxSlingImpact.mp3"), SetVariable("button_clicked", True), SetVariable("birds_shot", birds_shot + 1), Jump("check")]
    if button_clicked:
        timer 0.5 action Play("sound", "sfxSlingLoad.mp3")
        timer 1.5 action [SetVariable("button_clicked", False), Show("button")]

screen button2:
    modal True
    zorder 100

    imagebutton:
        yalign 0.9
        xalign 0.75
        if button_clicked:
            idle "button2_clicked.png"
            sensitive False
        else:
            sensitive True
            idle "button2_idle.png"
            hover "button2_hover.png"
            at tspmo
            action [Play("sound", "sfxSplat.mp3"), SetVariable("button_clicked", True), SetVariable("birds_shot", birds_shot + 1), Jump("check2")]
    if button_clicked:
        timer 1.0 action [SetVariable("button_clicked", False), Show("button2")]

image jaehrim tired:
    At("")
# The game starts here.

label start:
    scene bg contentw with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5
    pause 4.0
    scene bg intro with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5
    pause 2.0
    scene bg intro2 with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5
    pause 2
    menu:
        "Yes":
            jump explain
        "Skip":
            scene bg title with fade:
                zoom 1.05
            pause 3.0
            jump startfr

label explain:
    scene bg black with fade:
        zoom 3
    "{cps=50}In brief, the world has been invaded by all sorts of monsters."
    "{cps=50}One day, a prophecized saviour, Ellis, had appeared."
    "{cps=50}The military went to rescue him and bring him back safely to one of humanity's remaining fortified cities."
    "{cps=50}However, numerous monster attacks had wiped out the whole unit."
    "{cps=50}Not a single person, except Ellis, was left alive..."
    "{cps=50}Click {a=https://dontouchglazz.itch.io/night-of-dust}here{/a} to see part 1 on itch.io (optional)"

label startfr:
    scene bg black:
        zoom 3
    play music "ambNightmare.mp3" fadein 2.0
    pause 2.0
    scene bg sammydying1 with fade
    pause 1
    ss "Jaehrim.... protect Ellis..."
    cj "SAMMY, NO!!! Hold on just a little longer... please...!"
    pause 0.2
    cj "Dylan... Dylan! How long until reinforcements arrive!"
    cj " ...Dylan...?"
    pause 0.2
    scene bg dylanmutilated1 with fade
    pause 2
    cj "No..."
    cj "Sam- Sammy..?"
    cj "Do you know what happened to Dylan..?"
    scene bg sammyglitch with fade
    cj "Guys..."
    cj "This really isn't funny right now..."
    scene bg black with fade:
        zoom 3
    play sound "sfxGrowl.wav" volume 0.5 #cut
    queue sound "sfxBone.wav" #cut
    stop music fadeout 3.0
    pause 1
    cj "..."
    show screen ellis_flicker
    play music "choir2.mp3" volume 0.1 fadein 3.0
    pause 2
    scene bg ellisglitch1 with fade
    
    q "{font=fonts/Fuggles-Regular.ttf}{size=*3}Take... memories... so..." 
    q "{font=fonts/Fuggles-Regular.ttf}{size=*3}nothing ..."
    q "{font=fonts/Fuggles-Regular.ttf}{size=*3}free from all pain..."
    scene bg black with fade:
        zoom 3
    hide screen ellis_flicker
    stop music fadeout 3.0
    pause 3


    play music "ambOffice.mp3" volume 1.5
    pause 3
    scene bg office0 with fade
    pause 1
    j "{cps=30}F-f*ck...{w=0.5} not again..."
    e "Jaehrim? What's wrong? I am here to assist you if you need help."
    scene bg jaehwake with fade
    pause 1
    "{i}{cps=30}Ellis..."
    "{i}{cps=30}...he said he doesn't even remember anything... from that day..."
    scene bg black with fade:
        zoom 3
    scene bg officeday
    show screen jaehtired
    j "Ah. {w=0.2}It's just that there's been a lot on my plate recently, the paperwork has started piling up again. Nothing to worry about."
    show screen ellisnormal
    e "I'm glad to hear that's the only thing bothering you."
    play sound "vsfxSigh.mp3" volume 2
    j "I might not be able to get it all done on time..." #eyes clsoed
    e "Jaehrim, you are the hardest working person I have ever met."
    e "I'm sure if it's you, you can do- {w=0.5}{nw}" #ellis frown
    j "Please, stop. I can't..."
    j "...bear to look at you right now. Just, give me a moment."
    pause 1
    e "Of course."
    pause 1
    hide screen jaehtired
    hide screen ellisnormal
    scene bg black with fade:
        zoom 3
    "{i}{cps=30}...Dylan and Sammy... They should've lived instead..."
    "{i}{cps=30}I'm not..."
    "{i}{cps=30}...not worthy..." # jaeh eyes lcosed
    scene bg officenight with fade
    "{i}{cps=30}So tired..."
    show screen jaehtired
    j "When did the sun set?"
    j "Ellis, it's getting late, we should go home."
    j "Ellis?"
    pause 1
    j "He's left early again, huh?"
    j "Guess I'll see him at home then..."
    stop music fadeout 3.0
    hide screen jaehtired
    scene bg black with fade:
        zoom 3
    pause 1
    scene bg bedroom with fade
    show screen jaehtired
    j "God, it's so late... I can't wait to bed..."
    j "..."
    hide screen jaehtired
    scene bg black with fade:
        zoom 3
    pause 1
    play sound "sfxClothes.mp3"
    pause 1
    jump nightmare1
    

label nightmare1:
    play sound "ambForest.mp3" fadein 2.0 volume 4
    play music "forest.mp3" volume 0.25 fadein 3.0 
    pause 1.0
    scene bg forest with fade 
    pause 
    show screen sammyyoung
    s "Hey, Jaeh?"
    s "You look like an old man now,{w=0.2} hahaha!"
    show screen jaehtired
    j "Oh, hi Sammy."
    s "I'm gonna try out my new slingshot, wanna come?"
    s "You still have your old one right? Let's have a competition then!"
    j "{cps=20}Haah. Sure.{w=0.1}{cps=50} Just like the old times, right?"
    s "Yeah!! We're gonna go bird hunting!!" #give him a new expression here 
    pause 0.5
    j "Isn't that...{w=0.2} kinda of cruel?"
    s "Pfft. Who cares? Let's just go already!"
    j "Alright then, your aim probably sucks anyways."
    s "Yeah? Then how about the winner is who can shoot down the most birds!"
    j "{cps=20}Hmm. {cps=50}Deal.{w=0.1} You ready?"
    s "Of course."
    play sound "sfxSlingLoad.mp3"
    s "Bring it on, loser! {w=1}{nw}"
    jump game1

default in_loop = True

label game1:
    show screen button

label check:
    if birds_shot < 6:
        window hide
        if birds_shot < 3 :
            window hide
            if birds_shot == 2:
                jump bird2
            else:
                jump bird0
        if birds_shot == 5:
            jump bird5
    if birds_shot == 7:
        jump game1end
    else:
        pass

label bird0:
    window hide
    pause 2

label bird2:
    s "Haha! You suck!{w=4}{nw}"
    
label bird5:
    s "Old man, you've got skills! {p}But that still won't beat me!"



label game1end:
    hide screen button
    play sound "sfxSlingLoad.mp3" volume 0.8
    j "Uh, Sammy? Are we shooting... doves?"
    s "Yeah, duh, doves are birds too!"
    j "It's illegal to shoot them down y'know, since they're a symbol of peace..." #j tired, pupils moved to the side
    s "Who cares about that!"
    s "{cps=0}You don't deserve peace anyway{w=0.2}{nw}"   #young sammy eyes closed
    stop music fadeout 5.0
    s "The more time you spend talking, the less time you're slinging!"
    #Then a sfx plays as a "larger bird" gets hit

label nmbad1:
    play sound "sfxSlingImpact.mp3"
    pause 2
    play sound "sfxFallingMan.mp3" volume 2
    pause 1
    j "Uh... Sammy... what was that?"
    s "Why don't we take a look, old man?"
    hide screen sammyyoung
    hide screen jaehtired
    scene bg black with fade:
        zoom 3
    pause 1
    play sound "sfxGlitch.mp3"
    pause 0.2
    scene bg sammyrot
    pause 1
    play music "ambNightmare2.mp3" fadein 2. volume 0.5
    #Jumpscare: it's adult Sammy and it looks like he's been rotting for some time now (bg sammyrot)
    j "" #scared
    show screen sammydemented
    sd "" #demented
    sd "you killed us."
    #uhh add some crazy text stuff here
    sd "...\"protect Ellis at all costs...\" yet you still live... are you afraid of death?{w=0.2} Or afraid of the dead?..."

    sd "we're a team.... captain.... "
    sd "we died like a team too.. together... together... you don't deserve to {cps=20}live {cps=50}again..."

    j "What- stop. Hold on, what do you mean \"live again\"?"

    sd "All in vain... all those deaths... our deaths... You ruined it... our sacrifices mean nothing now...."
    j "Hold on, ruined? What do you mean..? The prophecy...?" 
    j "It's still ongoing... because... Ellis is still alive...."

    sd ""
    sd "The blind leading the blind... how cute..."
    sd "I'll give you a hint: you defiled him..."

    j "What? What do you mean \"defiled\"?"
    j "I don't get it..."

    #scene bg elliscry
    sd "Whatever he once was... humanity's last HOPE... prophEciZed saviour... you defiled hiM... blAsphemER..."
    

    j "{cps=20}Stop... what are you even talking about...?"

    sd "human strength alone isn't enough to stave off the impending apocalypse..."
    #but now that's all you can rely on

    pause 1
    #Empty scene

    hide screen sammydemented
    "{cps=50}{size=*0.8}{k=2.5}You know this is all a figment of your imagination right?"
    "{cps=50}{size=*0.8}{k=2.5}You already know this information... but choose to ignore it."
    "{cps=50}{size=*0.8}{k=2.5}You dare find peace and solace during the aftermath of your own actions..."
    pause 0.6
    "{size=*0.8}{k=2.5}Such a horrible person..."

    pause 1
    #Empty scene
    show screen sammydemented
    sd "Me and Dylan lost our lives protecting others... but you died due to your own erroneous ways..."
    sd "You don't know anything about {size=*1.3}sACRIFICE..." 
    pause 1
    sd "{cps=20}You don't understand..."
    hide screen sammydemented
    hide screen jaehtired
    scene bg black with fade:
        zoom 3
    pause 2
    jump wakeup1

label wakeup1:
    stop music fadeout 3.0
    pause 3
    play music "ambRain.mp3" fadein 3.0 volume 0.5
    pause 2
    show bg bed1 with fade:
        zoom 1
    pause 1
    j "What- where am I?"
    j "My room... at home... that must have been a bad dream then..."
    pause 1
    j "...Only 1 A.M...? I have work tomorrow..."
    pause 1
    j "Defiled..."
    j "{i}The prophecized saviour... Ellis has been like any other normal guy so far..." #ellis crying scene with noise overlay
    j "..."
    j "I suppose it doesn't matter either way."
    j "Even if some better future {i}would've{/i} come to pass..."
    j "It hasn't yet."
    play sound "sfxClothing.mp3"
    pause 1.0
    j "{i}It doesn't matter... Nothing's wrong..."
    j "{i}The situation is just like before... before a promised saviour..."
    j "...except we have much less manpower."
    pause 0.5
    j "Hell..."
    j "Sacrifices... if we didn't bother with saving Ellis, we would have more manpower right now..."
    j "...God, I can't deal with this right now. Back to sleep."
    pause 1
    j "I hate sleeping..."
    play sound "sfxClothes.mp3"
    scene bg black with fade:
        zoom 3
    stop music fadeout 2.0
    pause 1.0
    jump nightmare2

label nightmare2:
    pause 1
    scene bg kitchen with fade
    pause 1.0
    show screen jaehtired
    j "No... not here...." #scared, vs. in a domestic, warm setting, contrast, inside the house
    play music "kitchen.mp3" fadein 2.0 volume 0.3
    show screen dylanyoung
    d "Jaehrim! You're finally here!" #young Dylan happy
    d "C'mon, you promised to help out in the kitchen!"
    pause 1
    j "...I don't want to..."
    d "Stop dragging your feet! The faster we get this done, the sooner we can have dinner!"
    play sound "sfxPlastic.wav"
    d "Here, go to the cutting board and cut this up into chunks."
    play sound "sfxBoil.mp3"
    j "Do I even get a say in this matter?"
    d "C'mon! I'm busy with the pot right now!"
    d "I'll take over as soon as I'm done with this, okay?"
    j "Alright..."

    $ birds_shot = 0
    jump game2

label game2:
    show screen button2

label check2:
    if birds_shot < 8:
        window hide
        if birds_shot < 4 :
            window hide
            if birds_shot == 3:
                jump chop2
        if birds_shot == 6:
            jump chop5
    if birds_shot == 9:
        jump game2end
    else:
        pass

label chop0:
    window hide
    pause 2

label chop2:
    d "Hey! Watch where you're chopping!{w=4}{nw}"
    
label chop5:
    j "I think it looks about done now.{w=5}{nw}"

label game2end:
    hide screen button2
    j "Hey... this meat looks a bit off for it to be chicken..."
    d "I can't believe you noticed that!"
    d "It's actually the dove that Sammy brought back."
    pause 0.5
    j "What? We can't eat this...right?" #screen will have a slight nausea overlay?
    d "Why not?"
    d "Don't tell me you actually believe these things \"bring peace\" or whatever?"
    j "But still... it's not like we don't have other things to cook..."
    d "It's Sammy's hardwork that brought us this dove! It would be a waste to not use it, right?"
    j "Yeah... but they're like a symbolic, protected species..."
    d "Still an animal though, and animals are edible."
    pause 1.0
    d "Are you going to refuse to eat this food just because it's dove meat?"
    j "Uh, I don't think I'll end up eating it anyways."
    j "I'd rather eat something else though."
    pause 1.0
    d "Oh yeah! This reminds me..."
    stop music fadeout 1.0

label nmbad2:
    d "Y'know..."
    d "if it weren't for us...... Ellis would have died too... and we could have all passed on together..." 
    show screen sickaf
    play music "ambNightmare3.mp3" fadein 2.0 volume 2.0
    hide screen jaehtired
    hide screen dylanyoung
    scene bg kitchen with pixellate
    show screen jaehtired
    j "Not again. Stop."
    
    
    j "I'm not listening."
    j "I don't want to hear it."
    show screen dylanyoung
    d "My, aren't you ungrateful?"

    j "What?"

    d "We gave our lives... and yet you won't give us a couple minutes of your time..?"
    
    pause 0.5 
    d "You do know what a sacrifice is right?"

    j "Of course..."
    j "What are you getting at?"

    pause 0.5
    d "{i}\"An act of giving up something valued for the sake of something else regarded as more important or worthy\""
    d "Was Ellis worth it? I think so. He was the catalyst that could've empowered humanity..."
    d "Then we wouldn't have to live behind these walls and continuously throw away lives like collateral..."
    pause 0.5
    show screen sickaa
    d "I willingly gave up my life for that kinda of future." 
    d "You know I have three younger sisters right?" #make jaeh look less scared
    d "I would do anything in my power to see them living a better life than I am..."
    d "That's why I joined the military."

    j "...What are you getting at..?"

    d "I'm saying that you ruined that future."

    j "I didn't..."

    d "Have you paused to think why you're alive and we're not?"

    j "Not... really..."
    j "I didn't even know I died before tonight..."
    pause 1

    d "The difference is the fact that we protected Ellis \"at all costs\"."
    d "Your words, not mine."
    d "Our deaths were deliberate sacrifices. We chose to fight for a better future."
    pause 0.5
    
    #scene bg jaehrim stab
    d "You... were caught off guard. Died due to negligence."
    d "You never planned to actually forfeit your life for Ellis, did you?"

    pause 0.5
    j "I- you're wrong..."
    d "Am I, though?"
    d "In your final moments, did you pray for a better future, or to be saved from death?"
    pause 1.0
    j "I would... "
    pause 1.0
    j "I would've... prayed to live another day."
    j "..."
    j "I can't imagine wishing for a better future... without living to see it."
    pause 1.0
    #There's no point in wishing for a better future... If I can't see it myself.
    #I want so very badly to see the the day where the monsters no longer plauge the land
    
    j "I'm selfish... "
    j "...a horrible person..."
    pause 1.0
    d "Good."
    d "The first {size=*0.8} step is {size=*0.7}always..."
    stop music fadeout 2.0
    hide screen dylanyoung
    hide screen jaehtired
    hide screen sickaa
    hide screen sickaf
    scene bg black with fade:
        zoom 3
    pause 2


label wakeup2:
    play music "ambRain.mp3" fadein 3.0
    pause 2
    scene bg bed2 with fade
    pause 1
    j "...................."
    pause 1
    j "Am I.... really a bad person?"
    j "What am I even supposed to do..."
    j "The dead are dead, Ellis is just Ellis..."
    j "...I guess their sacrifices were meaningless after all..."
    play sound "sfxClothing.mp3"
    pause 1
    j "...3:00 a.m.?"
    j "Can't wake up now..."
    pause 1.0
    j "Also can't change the past..."
    j "...I don't know what to do... Sammy... Dylan..."
    pause 2.0
    j "..."
    j "...Back to sleep, I guess."
    scene bg black with fade:
        zoom 3
    pause 1.0
    play sound "sfxClothes.mp3"
    jump nightmare3

label nightmare3:
    stop music fadeout 4.0
    pause 3.0
    play music "sidewalk.mp3" fadein 3.0 volume 0.3
    scene bg sidewalk with fade
    j "Our old neighborhood...?"
    pause 0.3
    show screen sammyyoung
    s "Eewww Jaeh! You're knee's bleedinggg!!"
    show screen jaehyoung
    jj "Huh? Oh. {w=0.1}It is."
    s "Your fault in the first place for being so dumb!!"
    s "Imagine tripping, pffft-!"
    hide screen sammyyoung
    show screen dylanyoung
    d "Hey Sammy, don't be so mean!"
    d "Jaeh, do you want me to bandage it up?"
    hide screen jaehyoung
    hide screen dylanyoung
    scene bg black with fade:
        zoom 3
    jj "Ah... uh... no thanks."
    d "Here- It'll be quick."
    d "Promise."
    pause 1
    hide screen jaehyoung
    hide screen dylanyoung
    scene bg jaehknee with fade
    show screen sickaf
    jj "I..."
    d "I {i}want{/i} to do this for you, Jaeh."
    d "I'd trade my time for your health any day!"
    pause 1.0
    jj "........................" #scared
    d "What's wrong?"
    pause 1.0
    d "I just don't want to see you hurt... let me do this for you?"
    play sound "sfxSigh2.mp3"
    hide screen sickaf
    scene bg sidewalk with fade
    show screen jaehyoung
    jj "I..."
    jj "I don't know... if it's worth the effort..."
    show screen dylanyoung
    d "Why not? I just want- {w=0.2}{w}"
    jj "How about I do it myself instead?"
    d "Jaeh... sure, okay."
    hide screen jaehyoung
    hide screen dylanyoung
    pause 1.0
    scene bg black with fade:
        zoom 3
    play sound "sfxClothing.mp3"
    pause 1.0
    jj "Is it supposed to go like this...?"
    d "Ah, it's loose, lemme just fix it up..."
    play sound "sfxBandage.mp3"
    pause 1.0
    jj "Thanks..."
    d "Heh. It's no biggie."
    d "That's why we help eachother after all!"
    stop music fadeout 3.0
    d "There's just some things one person can't do alone..."
    d "...Jaeh..."
    q "...Jaeh..."
    q "...Jaehrim..."
    pause 1.0
    scene bg eyesbleary with fade
    pause 1
    e "Jaehrim? I woke you up because you're shaking. Is that a normal human reaction to sleep?"
    scene bg ellismorning with fade
    pause 1 
    j "Oh.. I'm alright. I was asleep. Just a bad dream... haha."
    play music "mainMenu.mp3" fadein 4.0 volume 0.5
    j "Well, I'm fine now because I'm awake! Wipe that frown off you face and gimme a smile!"
    #etc etc etc
    e "Smile? {w=0.2}But why? You already know I like your companionship."
    j "Hm. Well, you look happier when you do."
    pause 2.0
    j "Ellis?"
    e "Yes?"
    pause 1.0
    j "...Nevermind."
    j "Just had a weird dream, I'll talk to you about it later."
    j "Maybe."
    e "Sure."
    pause 2.0
    j "Are you hungry yet? I'll cook something for you."
    e "Can we have stew for breakfast?"
    j "You've had stew everyday for a month now, are you not tired of it?"
    e "I like stew. Statistically speaking, you make stew better anyways since you have the most experience with cooking it."
    j "Stew isn't my only specialty, y'know? You just haven't asked me for anything else yet."
    e "Well then, I am asking to help this time. I think I understand the regular process for stew-making now."
    j "That sounds great."
    stop music fadeout 1.0
    scene bg black with fade:
        zoom 3
    pause 2.0
    "{i}{cps=30}That day... I'm not sure if I died or not..."
    "{i}{cps=30}...I'm not sure if humanity will survive the impending monster invasion..."
    "{i}{cps=30}...I'm not sure if I can honor their wishes of seeing a better future..."
    "{i}{cps=30}...I'm not sure if I'm even a good person..."
    pause 1.0
    "{i}{cps=30}But I do know... that Sammy and Dylan were good people..."
    "{i}{cps=30}...And I do know... that out of the three of us, I'm the only one still alive."
    "{i}{cps=30}...I really don't want their sacrifices to be meaningless..."
    "{i}{cps=30}...I suppose that was my wake-up call, huh?"
    pause 1.0
    j "Let's go get started then, {w=0.2}Ellis."
    pause 1.0
    jump end

label end:
    pause 1
    play music "end.mp3" fadein 3.0 volume 0.4
    queue music "end2.mp3" volume 0.5
    scene bg credits1 with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5

    pause 3
    scene bg credits2 with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5

    pause 7
    scene bg title with fade:
        zoom 1.05
        xalign 0.5
        yalign 0.5
    pause 2.0
    scene bg black with fade:
        zoom 3
        xalign 0.5
        yalign 0.5
    pause 1.0
    "Click to end, or stay here and enjoy the music lol"
    stop music fadeout 4.0
    pause 4
    return

