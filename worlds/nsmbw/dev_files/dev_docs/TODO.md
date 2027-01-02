# TODO 
# Super Short term
- you should be able to also swap the icon on the menu
- In a future update will it be possible to beat W9 to unlock Bowser?
- i think ideally we would set up the options to basically be Blocksanity, then have the option to include ?-Blocks, Brick Blocks, Hidden Blocks (this one disabled by default) and roulette blocks, and then extra options using those such as disabling moving blocks, blocks in secret areas/rooms, etc.
  - so to me id probably say 2 list doing it this way
- ask for fuzzer hook the compares output across generation
- ask for fuzzer help with our macguffins
- ask for help reading prof file
- icons
  - time
  - boss health
  - world unlocked icons
  - new level elements
  - updated docs / descriptions around goal locks
- fix climb
- corupted save
- update docs
- Ask in dc about brres
- skip ambush 2 in world 8
- rework inventory powerups
- add back cannon levels
- running from non nsmbw source is broken
- Coin-5
- Sometimes able to access powerups when shouldn't
  - airship
- Revamp mushroom houses and enemies
- Check if ground pound block is diffrent, version dependent?
- complete rust code
  - need to compile seperate for each os?
- In that case:
  - Ground-pounding power-up blocks makes them pop out the top instead of the bottom
  - The Toad letter cutscene after 1-3 clear re-triggers when doing a normal clear after a hidden clear
  - Pausing and unpausing in quick succession (during BGM rando??) freezes gameplay (but not the game itself) and you must exit to the map
- fix apworld for ionium
- implement free hint if max out toud house


macOS
- https://github.com/bavario-lginc/DolphinToolExecutables
- test VM

Add logic to new level elements
- lift


- item: star timer
  - should make new catagory for these unlocks which we have multiple of ?
    - all should be usefull
      - how make backwards compat ? or just decide not combat
- item: pswitch time
- remake time item to just be additative
- > handle client side

- create images for new unlocks
- removing sorting might fix fuzzing error related to world unlock req star coin count etc


dissconnecting crashes client : often, need better wait: wait to disconnect until game loop finished

versionbump:
- remove auto save state features and mentions of it

want to remove level events
- would need to refactor powerups then


ambush locations
- rules
- send in client
  - doesnt work rn


mushroom houses in new way
- rules
- detect in client
- send in client


Rules for:
        Stomp       = "Stomp"
        TripleJump  = "Tripel Jump"
        FencePunch  = "Fence Punch" #debatable if this should be its own item

how to fix er : so not everything is sphere 0
  - rando enterences betwen levels in the same world

enemy shuffle : ??? Like the non ap randomizer ?
- fiugre out how to read and change levels 
- issue is that sprites are not loaded if they are not suposed to be in level

Enter part of world that locked on reloading
Lock left as trap

run long fuzzer compare sorting itempool and not
- ask for help in dc about specific error

remove events ? 
-> makes inven pow expencive


split world 9 in two
Link to generic getting started guid from setup

Check my slot data usage
Dont validate options in ut

- Make sure you can select wbfs 
- Make a scarry sound trap
- What do i want to randomize with bress? ? mario, worldmap color?, backgrounds
- Control secret exits like normal exits
  - Maybe do custom code similar to normal enterence  for secret exits
- Cannot optimize secret exits, check all every frame
- Game crash: see discord : 80359938
- Create a thread disscussing 0.5.0
- Fix item tracker display : smaller rows / colums?
- Figure out ut map enterences ?
  - Figure out how enterences work for displaying
- lock left trap
- Figure out way to proper logic with GER
- run debugger after large fuzzer run  : ask for help
- dount block
- green white bounce blocks
- So does rotating pink mushroom include rotating green mushroom?
- fence punching = progressive climb
- Corkscrew ? might not be fun
- fix ice floe ? at least try
- work on background shuffle
- fix 8-airship
- yoshi issue with pipe rando
- discord error: 800e24dc
- discord error: 80168464
  - us rev2, on loading save
  - guess has to do with forcing world1 but not updating node position
    - could either be fixed by not forcing un unlocked world (except on new save file) or updating node position
    - test by saving on ghost house with world1 unlocked


Goes without saying that better tracking would be great


Red coin rings and Roulette Blocks should be pretty simple

Randomized colors for the starcoins could be cool, or maybe they could have colors that are tied to what world they are in or something like that, idk random idea
Lastly a few level random element ideas ig:
Wobble Rock (8-1)
Giant Floating Log (5-3)
Floating Barrel (4-2)
Rotating Metal Castle Gear (1-Castle)
Yoshi Fruit (1-3) (4-5) (6-4)
Giant Wiggler (5-2)
Parabeetle (7-6)   *Parabeetle and Giant Wiggler are technically enemies but they act more like level elements 
Jumbo Ray (5-5)
Wiggling Mushroom Platform (8-1)
Stretching Mushroom Platform (4-5)
Stretching Line Block (9-2)
Player-Block (7-4)

remove hardcode from 6-Castle

create specific regions for each toad house

level shuffle plando is broken
maybe implement GER?

handle dissconnecting from ap more gracefully when not connected to dolphin

review PR

what to set level plando req too? 2/2 2/3 3/3(slow but successfull) ??

- Having powerup and taking damage
- Try diagnosing freezing on pausescreen: Try with just riivolution
- Hintmovie logic still doesnt take into acount randoed levels : no issue

why doesnt compile??!!
- why compile soooo large??? brres
- why doesnt test get run ?? How to set spaces??


## Playtest
- doesn't show errors when disconnecting on a failed dolphin hook
- sometimes a levels completion get sent when leaving levels, in between worlds  -> from levlel 9/10 to world without that level number
- retorarchivement off, hardcore on
- goaling
- cannons : level shuffle
- ambushes
- toad houses
  self.patch_triple_jump,
  self.patch_net_punch,
  self.patch_stomp,
- world 9 seperated into 2
  - update docs?
  - verify rules



## Bugs to fix
- due to match_server_state secret exits show up as completed
  - just once, when they are completed
  - maybe due to prossessing time?



## fuzzing error
- Could not access required locations for accessibility check
- starcoin_requirement_world_unlock breaks fuzzer
- same with bowser lock options


## Short term
- Add enemy ambush and toad rescue
- Do playthrough, document completion times for time logic
- Inventory pow doesn't work on other save files
- toad rescue location
- toad house doesn't work to set, probably needs to update other location too
  - toad add1  80c807f0
  - toad add2  80c80f22
- Make secret exit items to reunlock them
- Figure out how to change HM unlock condition?
- To-do:  prompt to watch hint movie
- Need spin to get off vine and yoshi
- look up hint movie prossessing in ghidra
- shuffle coin and battle levels with normals
- add 1ups as locations to world : needs option : keep secret until logic
- Look in regi for sand storm and meteor : see if is just an easy flag to change?
- look for doStateChange
  - can improve climb and swim
- Fix inventory pow on other savefiles
- Can't leave vine without spin jump
  - rework climb
- why does global mutation fuzzer hook fail at settings??
- Rework timer modifier option
- on_progressive should req that powerup and super mushrom are both received while on should depend on outside powerups
- implement method to read arc files : needed to change names of subfolders
- Another actual logic check is you can get 4-4 starcoin 1 with just penguin suit and swim, swimming at the pipe at the right angle and spamming swim allows you to bypass the the need to hit the p-switch
- Sprite table start 	8030a340	8031ab4c
- Rando enemies: option if remove or add them
- Rework modifiers slightly so that they don't cause issues any more
- What happens when resync state with level comp off
- Edit data of pa0_jyotyu to change its color 
  - or download versions and create patch files
  - https://discord.com/channels/673369321522593794/1295786310694342691/1295786310694342691
- Shuffle sprite table? How much will explode?
- Publish can't move left patch in nsmbw dc
- Improve how swim locks
  - Improve error messages
- Write to GameFlag_e?
  - enable debug things etc
- Add local multiplayer to docs
- Match server state it might be nice to have this automatically done after every death/level complettion/etc if possible
- Make early items an option
- !MANUAL BACKGROUND RENAME WORKS!
- Edit star coin level icon : new image
  - gameScene.arc
- Rework swim?
- do complete playthrough, add spin jump and jump logic + time logic
- put HM descriptions in client
- fix climb, ?switch
- make switches progressive with new patch?
- yoshi req spin to get free from
- 6-5 swim does not work on moving water
- fix wall slide patch, make it smarter
- improve peach castle starcoin patch
- get swim to be handled in game
- Level shuffle crashes hint movies
  - it is due to starting locations not being registered
- freez when clear toad house
  - on some music shuffle seeds
- Level clear = unlockable item??
  - each level would need to be unlocked separately  
- music shuffle feels weird and unintuitive : not looping etc, some jingles still included?
- Pop-up in game after beating 8-A
  - can I steal somene from in game or does it need custom code?
- Create built in map tracker
- Dolphin debug to find whitch function responsible path unlocks
- CAN get out of logic with seperete worlds, levels unlocked: e.g 3-G 
- Ask in NSMBW dc how difficult adding UI elements is.
- Rename raw rules to rule_data?
- fix webp alpha images not loading
- Maybe create custom kivy tab for launching game
- map page move around levels for level shuffel
  - dynamically extract and change our pop tracker pack???
  - ask UT for supporting python code instead of lua?
  - change internal UT??


## Tracker impovmentes
Locations
- Hint movie map
- map for each level
- inventory pow overview?
- toadhouse help
Items
- world unlock
- boss heath
- time


## Logic
- oneups_sanity (and which levels)
- nintynine_coin_sanity (and amount)
- red_coin_ring (and which levels)
- roulet_block (and which levels)
- blocks_sanity (and id for each block in each level)


## Broken versions
# EU 1
- Movement

# EU 2
- Filler on other save files, in level check failing?

# US 1
- Movement broken
  - Water
  - Spin
  - Crouch
  - Walljump (slide)


## FUZZER erros
-  world_comp_priority : false
-  starcoin_requirement_world_unlock : {} 
These 2 yaml restraints fixes most of fuzzing errors, especially `starcoin_requirement_world_unlock` is bad in fuzzing


## Mid term
- Implement graphics for Hint movie shop
  - Try to change hm menu to show which movies unlocks which items 
  - Need to include new messages.arc and some patch code
- Create functions that are called at start/end of level instead of continuously? (to optimize code)
  - Remove having to loop though all checks each frame?
- Bases on death messages create an ingame text message
- Change how world9 and peach function for better savestates : edit how worlds unlock, could try follow save address in dolphin
- make all levels unlock from start of world
- Use persistent storage? for save file data instead of creating files?
- Implement light geck-code parsing?
- World enemies
  - exists specific memory location
- Rescue toad on world map
  - exists specific memory location
- Protocol
  - Damage-link
  - Trap link
  - Filler link
    - Have a feature that on completion sends out filler/trap items to the MW when complete repeatable checks
- Improve level handling by actually changing the proper addresses
  - Figure out how levels are stored in memory/ how its decided which level to load
  - look into how level editors work : should play around with them
  - and search for info in dc
  - How/where is the games level / enemy info loaded : look at mod tools, figure out if can replace
  - decompile some level files, look at their structure, same with world map
- Reenable part of climb that dissabled due to freezes
- Auto download custom levels to shuffle with
  - can use some backwards levels
- Add loc for getting 100 normal coins in a level?
- Unlock enemies as items?
  - Can I block them like checkpoint?
  - options
    - start all item remove them
    - start none, trap item add enemy types
  - do this for other level parts like seesaw?
- Suggestion: make local_items take an amount
- Ask AP-world dev for x% of filler should be local option
  - Ask about x% local filler
- locations for simple things ? 100 coins, top of flagpole, 100 lives, 100 inventory pow, etc ?
- Kamek patch to detect if ap is connected
- Hm option: cumulative but order is sorted after hm unlock order
- Is there a way in game to see how many worlds you need to complete if you set the yaml to be random? If not, I would like to suggest some way to notify the player how many they need, maybe in peach's castle or something?
- Don't know how possible it would be, but could there potentially be a starcoin counter on the overworld ui under the level/lives to keep track of how many are collected?
- Change hint movie names to indicate prog, trap, useful
- Multiplayer have separate pow restrictions
- Should probably store levels completed in data storage instead of looking at level completion
- patch not need watching hint movies
- brick rando: look at EN_OBJ_HATENA_BLOCK, daEnBlockMain_c
- Make penguin progressive?
- Hint movies does not work on other save files?
- Add support for other savefile
- transition movments to riivolution
- "progresive world"
  - this is kind of a completely unrelated thought, but i was thinking what if there was a version of the ap where instead of unlocking worlds randomly you always unlocked them in order? idk how interesting it would be, but the idea essentially is that you would have to beat every castle / airship stage and beat each world type of thing
  - yeah, like youd always start in world 1, then go to 2 and maybe you also have to  beat the castle before moving on
  - i think the idea is alot more interesting in the context of level rando
  - "difficult scale level rando"
- control level rando:
  - keep levels in same world
  - scale by difficulty
- Nsmbw: checkpoint item unique for each level?
- Skip file selection : load directly into the game
- macOS
  - doesnt have dolphin tools : have to recompile myself?
  - need a mac VM

  


## ER
- Create logic https://github.com/ArchipelagoMW/Archipelago/blob/main/docs/entrance%20randomization.md**
  - design new system
    - needs named tuple
  - have each entrance or subarea be its own region
  - convert old logic to new logic
  - separate pipes, doors etc into their own category
- World
  - implement er from docs
  - send it in slot_data
- Client
  - read and convert slot_data
  - Randomize pipes, doors, other transitions
  - Starting on world map

## Difficult small bugs to fix
- Hint movies that requires all level completion don't work in game : vertify still problem
- game randomly freezes : inconsistent experience
- goomba patch errors when level doesn't goomba: rough write
- HM5 : all hm requring castle comp
  - might be problem with patch for skipping world unlocks
- Som hm req cannon comp
- Peach castle is weird when hint movies appear / not
- Slotlock does not work
- Hint movies and level shuffle cannot coexist
- After i beat the mushroom house it just freezes me there
- I understand for the ones that are just jingles, but a lot of others like the world map themes wouldn't loop if they were put in a level
- sometimes freeze after paus menu
  - after loading savestate when the riivo patch have been redone
- returning to 6-5 on the map after dying softlocks - the game is still running like normal but mario isn't on screen and controller input is disabled. closing game+client and reopening fixes it. apworld 0.4.1, game is us ver2.
- fails global mutation on settings
- picking up a POW block didn't work for someone with carry and spin jump


Summery poll
- Stabilty
- QOL
- Locations/ items
- Non ap rando

  
## Features
- Save toad / kill world enemy = hint/check
- CHEATS / Useful extra features
  - Double jump in air
  - Auto collect checkpoint
  - Start with powerup
  - Moon jump
  - Each level connection seperate item
    - https://discord.com/channels/673369321522593794/1396386889052983307/1396386889052983307
- Finding toad in level gives hint
- Unlocks : future planed movement
  - "climb_rocky_wall,, "canon pipes" "triple_jump"
  - "noteblock" (daEnWhiteBlock_c::makesBounce_maybe),, stopmping on enemeies
  -  "hold_rope" (3-G) (Hang action?),   "climb_fence" (checkNetPunch makes spin forever)
  - item that removes the world map vines in world 5
- TRAPS
  - Sandstorm
  - Darkness
  - Meteor
  - Stun / freez trap : mario → ice block
  - Spawn enemies
  - Auto scroll
  - Speed up / slow down game clock
  - Ice physics
  - Trap to put game in thrown state
  - color / flip scrren : as trap?
- FILLER 
  - Gain this levels check point
  - Get toad house (beginning of world) : toad house is in MJ..game.. files, should be easy tm
  - Insta kill all enemies
  - screen clear gp : give player x amount
  - spawn random objects
- Features from gecko
  - fall damage trap
- LOCATIONS
  - 100 coins  : store # amount coin enter, add a watch for when it loops around
  - 1 ups : just look at if player life increase: not from coin
  - red ring : easy if can find adress
  - ?block / specific coin : difficult
  - Roulette block
  - Yoshi eat fruit
  - Discover each room
  - Killing each enemy type
  - Top of flagpole
  - P-switch as locations
  - flagpool score as location?
- ITEMS
  - Enemy remove : should work same as checkpoint
  - Enemy add (trap item): readds enemy, works as above
  - Tilting plattform


## Game patches
- Skipp playing hint movies when buying them
- Update world map - file
- AP-images for toad houses
- SMW like powerup storage


## Long term
- Get rid of keyboard
- Fix so work with multiple dolphin instances
- Add support for other mods: pipe rando, mkwcat 8player, newer (needs logic), etc
- Actual deathlink messages
- Shuffle with custom levels (no logic)
- Unlock other charactes (no gameplay) with player 1 change character fix
- Difficullty patch levels : make levels harder, similar to other mods, if settings enabled for this
- Have character be randomized and unlockable
- Chance for level to be replaced by backwards version
 think about abstracting apworld so can support mods?
  - ask mods if newer would be ok?
  - what to have diffrent worlds with diffrent game names : that just changes game name + file name + common and raw_rules + maybe modifiy client



## Features I (Miiroun) will not implement
- Native wii support
