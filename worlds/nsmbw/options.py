from Options import *
from .Common import *

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import NSMBWworld

class AlternativeGoal(Choice):
    """
    Which goal to have
    Bowser      : Beat 8-C
    Starcoin    : Have goal_starcoin_unlock to specify amount
    Hintmovie   : Have all hintmovie locations
    Levels  : Beat x amount of levels to goal, uses goal_level_unlock to specify amount
    """
    display_name = "Alternative Goal"
    option_bowser = 0
    option_starcoins = 1
    option_hintmovies = 2
    option_levels = 3

    default = option_bowser


class TrapChance(Range):
    """
    The percentage ratio of fillers that will be traps.
    """

    display_name = "Trap Chance"

    range_start = 0
    range_end = 100
    default = 15


class StarcoinSanity(Toggle):
    """
    If enabled will include 231 star coins as locations and items.
    If disabled will still create the star coins as ap items but place them in their vanilla locations.
    """
    display_name = "Starcoin Sanity"
    default = True

class StarCoinCollectImmediately(Toggle):
    """
    If enabled will send checks for star coins directly when collected,
    otherwise will send them on level completion.
    Does NOT impact logic, you will still be expected to complete a level before its star coins are in logic.
    """
    display_name = "Star Coin Collect immediately"
    default = True



class RandomizeAbilities(Toggle):
    """
    If ability randomizer should be enabled. (former movement rando)
    If enabled will shuffle all abilities in Abilities Included into the item pool
    They will need to be unlocked to be used.
    """

class AbilitiesIncluded(ItemSet):
    valid_keys = set(ABILITIES) - {
        ITEM.ABILITIES.ButtonUp.ButtonRight.value,
        ITEM.ABILITIES.ButtonLeft.value,
        ITEM.ABILITIES.ButtonDown.value,
        ITEM.ABILITIES.ButtonUp.value,
        ITEM.ABILITIES.Jump.value,
    }

    problematic = {
        ITEM.ABILITIES.Climb.value,
        ITEM.ABILITIES.SpinJump.value,
    }
    __doc__ = f"""
    Which abilities: {valid_keys} are shuffled into the item pool.
    Requires Randomize Abilities to be enabled.
    Consider not enabling run on your first attempt since it slows you down significantly.
    More abilities exists as secret options as they have issues.
    They are: {problematic}
    """


    default = valid_keys - problematic


class RandomizeLevelElements(Toggle):
    """
    Whether level elements (also called level gimmicks) should be shuffled into the item pool.
    Uses the list from LevelElementsIncluded
    """

class LevelElementsIncluded(ItemSet):
    valid_keys = set(LEVEL_ELEMENTS) - {
        ITEM.LEVELELEMENTS.Lift.value,
        ITEM.LEVELELEMENTS.Pipe.value,
        "a",
        ITEM.LEVELELEMENTS.RedCoinRing.value,
        ITEM.LEVELELEMENTS.Spring.value,
        ITEM.LEVELELEMENTS.POWBlock.value,
        ITEM.LEVELELEMENTS.GlowBlock.value,
        ITEM.LEVELELEMENTS.Lamp.value,
        ITEM.LEVELELEMENTS.Barrel.value,
        ITEM.LEVELELEMENTS.IceBlock.value ,
        ITEM.LEVELELEMENTS.PropellerBLock.value ,
        ITEM.LEVELELEMENTS.BouncyCloud.value ,
        ITEM.LEVELELEMENTS.TiltLift.value ,
        ITEM.LEVELELEMENTS.SnakeBlock.value,
        ITEM.LEVELELEMENTS.SpineCoaster.value,
        ITEM.LEVELELEMENTS.RotatingPinkMushroom.value,
        ITEM.LEVELELEMENTS.Raft.value,
        ITEM.LEVELELEMENTS.Lift.value,
        # IceFloe         = "Ice Floe" crash the game in 3-4
        ITEM.LEVELELEMENTS.SandPillar.value,
        ITEM.LEVELELEMENTS.LavaRock.value,
    }
    __doc__ = f"""
    Which level elements: {valid_keys} are shuffled into the item pool.
    Requires Randomize Level Elements to be enabled.
    The only valid none default option is pipe, which still is required for most world starts.
    """
    default = valid_keys - {
        "a",
    }


class RandomizeEnemies(Choice):
    """
    (Experimental)
    Whether to enable / disable enemies with items
    Off : this option does nothing
    Add : Trap items will be added to the pool that adds a specific enemies. You start without enemies
    Remove : Filler items will be added to the pool which removes
    """

    option_off = 0
    option_add = 1
    option_remove = 2
    visibility = Visibility.none


class EnemiesIncluded(ItemSet):
    valid_keys = set(ENEMIES)
    __doc__ = f"""
    Enemies: {valid_keys} are shuffled into the item pool.
    Requires randomize_enemies to be set to add or remove for this to do anything
    """
    default = valid_keys
    visibility = Visibility.none



class RandomizePowerups(Choice):
    __doc__ = f"""
    Will randomize {POWERUP_UNLOCK}. Notably Star counts as an ability.
    off :Powerups behave as vanilla.
    on : Powerups will require the archipelago item to collect in game.
    on_except_mushroom: (recommended) Like on except Super Mushroom is unlocked from start. 
    on_progressive: Treats all powerups as Super Mushroom if the item Super Mushroom is not received.
    """
    display_name = "Randomize Power-ups"
    option_off = 0
    option_on_except_mushroom = 1
    option_on_progressive = 2
    option_on = 3
    default = option_on_except_mushroom

class RandomizeProgressives(OptionCounter):
    valid_keys = PROGRESSIVE.keys() - {
        ITEM.PROGRESSIVE.LevelTime,
    }

    __doc__ = f"""
    How many of each progressives to be in the pool.The maxs is
    {[(key,PROGRESSIVE[key]) for key in valid_keys]}
    Setting them to 0 will turn that feature of
    For time
    Will make your starting time be separated into discreet section and you will start with one.
    E.g. if 5 then you will start with 100 mario seconds and each time item will give you 100 more,
    if 2 then start with 250 mario seconds and one time that unlocks 250 more.
    Select O if you want to disable this option.
    If enabled all kopalings will start out with having X health.
    This number is reduced by 1 for each Boss Health item you receive

    """
    default = dict([(key, 0) for key in valid_keys])



class HintMovieSanity(Toggle):
    """
    Hint movies in peach castles are locations, adds 65 locations.
    You will need to receive starcoin items and complete levels to buy them.
    Incompatible with level shuffle
    """
    display_name = "Include Hint Movies"
    default = False

class HintMovieShopPriceLogic(Choice):
    """
    This option changes how logic for hint movies is decided.
    free (recommended)            : Hint movies does not cost starcoin items, just needs levels to be unlocked.
    ordered                       : Logic assumes you buy the movies in order, doing otherwise messes with logic (and can very rarely make you seed unbeatable).
    all                           : Logic assumes you have all star coins before a movie is in logic. This causes them to be very late spheres.
    progressive (not implemented) : Groups hintmovies together and requires all in that group to be bought before unlocking next group.
    """
    display_name = "Hint Movie Shop Price Logic"
    option_free = 0
    option_ordered = 1
    option_all = 2
    option_progressive = 3

    default = option_free

class HintHintMovies(Toggle):
    """
    Free hints all hint movies when you reach Peach's Castle.
    """

    default = True

class StarCoinShopMultiplier(Range):
    """
    A multiplier for what a star coin is worth when buying from the hint movie store.
    """
    display_name = "Starcoin shop multiplier"
    range_start = 1
    range_end = 10
    default = 3


class LevelCompletion(Toggle):
    """
    All level clears are locations.
    Adds 231 locations.
    (Strongly recommended to enabled).
    """
    display_name = "Include Level Completion"
    default = True


class ShortcutSanity(Choice):
    """
    on :Turns all secret exit and some normal exits into locations and unlockable items.
        Exits still needs to be unlocked as vanilla to be able to be used.
    off : Most shortcuts behave as vanilla
    """
    display_name = "Include Shortcuts"
    option_off = 0
    option_on = 1

    default = option_on


class OneupsSanity(Toggle):
    """
    Implemented without logic.
    """
    visibility = Visibility.none


class NintyNineCoins(Toggle):
    """
    Implemented without logic.
    """
    visibility = Visibility.none


class RedCoinRing(Toggle):
    """
    Implemented without logic.
    """
    visibility = Visibility.none


class RouletBlock(Toggle):
    """
    Implemented without logic.
    """
    visibility = Visibility.none


class BlockSanity(Choice):
    """
    Implemented without logic.
    """
    option_disabled = 0
    option_powerup_blocks = 3
    option_coin_blocks = 5
    option_brick_blocks = 7

    default = option_disabled
    visibility = Visibility.none

class AmbushSanity(Toggle):
    """
    Beating each enemy ambush (3 per world) is a location
    """

class ToadHouseSanity(Toggle):
    """
    Clear each toad house is a unique location
    """


class TopOffFlagpole(Toggle):
    """

    """
    visibility = Visibility.none


class KillEnemies(Toggle):
    """

    """
    visibility = Visibility.none


class LogicDifficulty(Choice):
    """
    If hard will make locations that require glitches to be in logic,
    recommended to normal.
    Easy                 : Logic should mostly account for "vanilla" solutions, trivial platforming.
    Normal (Recommended) : Still easy platforming, but some creative solutions will be in logic.
    Hard                 : Logic expects you to do very hard skips
    """
    display_name = "Logic Difficulty"

    option_easy     = 1
    option_normal   = 3
    option_hard     = 5
    #option_extrem = 7
    default = option_normal
    #visibility  = Option.visibility.none

class LogicOutsidePowerups(Toggle):
    """
    If on then solutions involving bringing powerups from outside the level will be considered in logic.
    """
    display_name = "Logic Outside Power-ups"
    default = True

class StartingWorld(Choice):
    """
    Select the world you want to start with, or keep it at random.
    """
    display_name = "Starting World"
    option_world1 = 1
    option_world2 = 2
    option_world3 = 3
    option_world4 = 4
    option_world5 = 5
    option_world6 = 6
    option_world7 = 7
    option_world8 = 8
    default = "random"

class StarcoinRequirementWorldUnlock(OptionCounter):
    """
    How many starcoins should be required to unlock a world
    """
    min = 0
    max = 200 # set this low to lower risque of gen failure

    default = {
        "1" : 0,
        "2" : 0,
        "3" : 0,
        "4" : 0,
        "5" : 0,
        "6" : 0,
        "7" : 0,
        "8" : 0,
        "9" : 0
    }
    valid_keys = default.keys()
    visibility = Visibility.none


class World9UnlockCondition(Choice):
    """
    BETA
    Select in which way world 9 levels will be unlocked
    Linear      : 9-1 req 20 SC, 9-2 req e0 SC, etc.
    Gaussian    : The unlocking will be a gaussian distribution with mean = 80 SC and standard deviation = 40 SC
    Unlocked    : Not locked
    """
    display_name = "World 9 Unlock Condition"
    option_linear = 2
    option_gaussian = 3
    option_unlocked = 4

    #default = option_gaussian
    default = option_unlocked
    visibility = Visibility.none

class IncludeNumberInventoryItems(Range):
    """
    A location that gets collected when you collect a powerup to your inventory, e.g. from a toad house or beating overworld enemy.
    These locations are very grindy, do not increase above 100, or set to random on your first playthrough.
    Recommend value less than 40
    """
    display_name = "Include Inventory Items"
    range_start = 0
    range_end = 999
    default = 0
    visibility = Visibility.none


class InventoryItemHintsPercentageChance(Range):
    """
    After send all your inventory items will you have a chance to get a random location hint.
    This change is specified as a percentage.
    """
    range_start =  0
    range_end = 100

    default = 20

class WorldCompPriority(Toggle):
    """
    Makes half world completion and world completion priority locations -> they will have a good item.
    Causes generation failures ~0.5% if enabled.
    """
    display_name = "Make World Completion Priority"
    default = False
    #visibility = Visibility.complex_ui

class GoalStarcoinRequirement(Range):
    """
    Requires at least x star coins to unlock your goal.
    Recommended to have bellow ~ 200 to not get fill errors
    """

    range_start = 0
    range_end = 231

    default = 100

class GoalWorldRequirement(Range):
    """
    Requirement of beating at least x of worlds to unlock your goal.
    """

    range_start = 0
    range_end = 8 # world 1-7 and 9

    default = 2

class GoalLevelRequirement(Range):
    """
    Requirement of beating at least x of levels to unlock your goal.
    """

    range_start = 0
    range_end = 77

    default = 0



class DeathLinkGroup(FreeText):
    """
    Death Link only applies to players with an identical Group name.
    Games that don't support the Group option count as having an empty group name.
    """
    display_name = "Death Link Group"
    rich_text_doc = True
    default = ""

class DeathLinkAmnesty(Range):
    """
    How many deaths it takes to send a deathlink.
    Keep at 1 for every death to send.
    """
    display_name = "Death Link Amnesty"
    range_start = 1
    range_end = 100

    default = 5

class DeathLinkGrace(Range):
    """
    How many deathlinks it takes to receive a death.
    Keep at 1 for every death to be received.
    """
    range_start = 1
    range_end = 25

    default = 1



class AmountSupportReceived(Range):
    """
    Sets the amount of 1ups and powerups send to inventory when receiving their corresponding items.
    If set to -1 it will randomize between 1 and 10 each time you get an item
    """
    display_name = "Amount Support items received from ap-items"
    range_start = -1
    range_end = 100

    default = 5

class FillerItems(OptionCounter):
    """
    Select which filler items and in which ratio to be generated.
    """
    display_name = "Filler Items"
    valid_keys = set(FILLER)
    min = 0
    default = dict(Counter(FILLER * 10)) # this is a really ineffective way of doing this, since we create a temp list 10 times the length of FILLER

class TrapItems(OptionCounter):
    """
    Select which trap items and in which ratio to be generated.
    """
    display_name = "Trap Items"
    valid_keys = set(TRAPS)
    min = 0
    default = dict(Counter(TRAPS * 10)) # this is a really ineffective way of doing this, since we create a temp list 10 times the length of TRAPS

class PercentageFillerForcedLocal(Range):
    """
    Forces approximately x% of filler to be (early) local items.
    """
    display_name = "Percentage Filler Forced Local Only"
    range_start = 0
    range_end = 100

    default = 0
    #visibility = Visibility.none


class ModifierMultiplierPercentage(Range):
    """
    Modifiers are temporary buffs / debuffs gained from filler / traps.
    The length of all modifiers are multiplied by this percentage.
    Modifiers still clears on death.
    """
    display_name = "Modifier time Multiplier Percentage"
    range_start = 1
    range_end = 1000
    default = 100


class EnemyShuffle(Toggle):
    """

    """
    visibility = Visibility.none


class LevelShuffle(Choice):
    """
    Shuffles the level order.
    off : Vanilla
    on : Moves around levels
    off_respect_plando : Like off except if you have any level_shuffle_plando they will be respected
    """
    display_name = "Level Shuffle"
    option_off = 0
    option_on = 1
    option_off_respect_plando = 2

    #option_same_world = 3
    #option_weighted = 5

    default = option_off_respect_plando

class LevelShuffleBossLock(Choice):
    """
    Whether to allow boss levels to be freely placed or for they to stay in their vanilla placements (just shuffled around)
    nolock : Places no restriction on level placement
    lock_types : Airships to airships, castles to castles, towers to towers
    lock_positions : Towers, Castles and Airships
    lock_end_of_world : The last level of each world will have a bossfight
    """
    option_nolock = 0
    option_lock_types = 3
    option_lock_positions = 5
    option_lock_end_of_world = 7

    default = option_lock_end_of_world

# - also i was thinking about the randomization itself and i agree that the world clears should end on boss stages but why not let it be any boss level?

class LevelShuffleEnemyAmbushes(Toggle):
    """
    Shuffles the enemy ambush stages
    """
    default = True

class LevelShuffleCoinWorld(Toggle):
    """
    Shuffles the World-Coin levels into the normal level pool
    will remove 5 levels at random to replace them
    """

    default = True

class LevelShuffleCannons(Toggle):
    """
    Shuffles the Cannon levels among the regular level pool
    """

    default = True

class LevelShuffleRemove(OptionList):
    """
    An option to remove up to 5 levels.
    This is archived using level plando to replace coin levels.
    Will not work for levels with secret exits,
    """
    # make this work on none level shuffle
    # - just make non level plando fill in the best it can when stuff is plandoed
    valid_keys = LEVEL_NAMES

class LevelShufflePlando(OptionDict):
    """
    Allows you to plando level shuffle
    syntax:
        1-1 : 1-2
        Coin-1 : 9-7
    This will replace 1-1 with 1-2 and Coin-1 with 9-7, effectively removing it from the randomizer
    Be mindful, some levels cannot be moved and some require specific conditions.
    E.g. 3-4 cannot replace 3-5 due to inability to reach button,
    Levels with secret exits must replace each-other,
    see a full lists of limitations in the docs.
    """
    display_name = "Level Shuffle Plando"

    valid_keys = LEVEL_NAMES
    valid_items = LEVEL_NAMES
    value : Dict[str, str]
    default  =  {}


class MusicShuffle(Toggle):
    """
    WARNING: Causes caches on some seeds, may need manual removal.
    Shuffles the background music and sound effects.
    """
    display_name = "Music Shuffle"
    default = False


class BackgroundShuffle(Toggle):
    """
    Shuffles the level backgrounds.
    """
    visibility = Visibility.none


class PalletShuffle(Toggle):
    """

    """
    visibility = Visibility.none


class TileSheetShuffle(Toggle):
    """
    Shuffles the Pa0_jyotyu textures, changes the looks of ?-blocks and brick blocks
    """
    display_name = "Tile Sheet Shuffle"

    default = False
    #visibility = Visibility.none

class EnemieShuffle(Choice):
    """
    Shuffles the in game enemies
    Logic does not account for changes
    """
    option_off = 0
    option_on = 3

    default = option_off
    visibility = Visibility.none

class EntranceRandomizer(Choice):
    """
    Where to enable pipe (and door) randomizer
    currently no logic
    """
    option_off = 0
    option_on = 3
    
    default = option_off
    visibility = Visibility.none


class ImportantEarlyItems(Toggle):
    """
    Marks some important items as early, resulting in a more fun playthrough.
    """
    default = True


class WorldUnlock(Choice):
    """
    Separate : Most worlds requires 2 items to unlock secnond half of (except world9), lessens risk for getting BK:ed
    Single : All worlds are unlocked with a single item
    Progressive : You unlock world in order of 1 to 9
    Unlocked : All worlds start unlocked
    """
    display_name = "Worlds Unlocks"

    option_separate = 1
    option_single =  3
    option_progressive = 5
    option_unlocked = 7

    default = option_separate


class LevelUnlock(Choice):
    """
    How levels are unlocked in game
    Vanilla = levels are unlocked like vanilla
    All_unlocked = You start with access to all levels in your world
    """
    display_name = "Levels Unlocks"
    option_vanilla = 1
    option_all_unlocked = 3
    #option_requires_item = 5

    default = option_vanilla

class ExcludedWorlds(OptionSet):
    """
    If you enter a world here they will be completly removed from the seed,
    They wont have a level item and they will not be able to be unlocked
    Useful if you want a smaller multi-world
    """
    valid_keys = set(f"World{i}" for i in range(1,9+1))




@dataclass
class NSMBWOptions(PerGameCommonOptions):
    level_completion : LevelCompletion
    shortcuts_sanity : ShortcutSanity
    hint_movie_sanity : HintMovieSanity
    starcoin_sanity                         : StarcoinSanity
    include_inventory_powerups              : IncludeNumberInventoryItems
    inventory_item_hints_percentage_chance  : InventoryItemHintsPercentageChance
    oneups_sanity                           : OneupsSanity
    nintynine_coin_sanity                   : NintyNineCoins
    red_coin_ring : RedCoinRing
    roulet_block : RouletBlock
    block_sanity : BlockSanity
    kill_enemies : KillEnemies
    top_off_flagpole : TopOffFlagpole
    ambush_sanity : AmbushSanity
    toadhouse_sanity : ToadHouseSanity


    randomize_powerups : RandomizePowerups
    randomize_abilites : RandomizeAbilities
    abilites_included : AbilitiesIncluded
    randomize_level_elements : RandomizeLevelElements
    level_elements_included : LevelElementsIncluded
    randomize_enemies : RandomizeEnemies
    enemies_included : EnemiesIncluded
    randomize_progressives : RandomizeProgressives


    alternative_goal : AlternativeGoal
    logic_difficulty: LogicDifficulty
    logic_outside_powerup : LogicOutsidePowerups
    starting_world: StartingWorld
    starcoin_requirement_world_unlock: StarcoinRequirementWorldUnlock
    world9_unlock_condition : World9UnlockCondition
    hint_movie_shop_price_logic : HintMovieShopPriceLogic
    hint_hint_movies : HintHintMovies
    starcoin_shop_multiplier : StarCoinShopMultiplier
    world_comp_priority : WorldCompPriority
    important_early_items : ImportantEarlyItems
    world_unlock : WorldUnlock
    level_unlock : LevelUnlock
    excluded_worlds : ExcludedWorlds

    amount_support_received : AmountSupportReceived
    filler_items : FillerItems
    trap_items : TrapItems
    trap_chance: TrapChance
    percentage_filler_forced_local : PercentageFillerForcedLocal


    goal_starcoin_unlock : GoalStarcoinRequirement
    goal_world_unlock : GoalWorldRequirement
    goal_level_unlock : GoalLevelRequirement

    death_link : DeathLink
    death_link_group : DeathLinkGroup
    death_link_amnesty : DeathLinkAmnesty
    death_link_grace : DeathLinkGrace
    starcoin_collect_immediately : StarCoinCollectImmediately

    modifier_multiplier_percentage : ModifierMultiplierPercentage

    enemy_shuffle : EnemyShuffle
    music_shuffle : MusicShuffle
    background_shuffle : BackgroundShuffle
    pallet_shuffle : PalletShuffle
    tile_sheet_shuffle : TileSheetShuffle

    level_shuffle                   : LevelShuffle
    level_shuffle_boss_lock         : LevelShuffleBossLock
    level_shuffle_enemy_ambushes    : LevelShuffleEnemyAmbushes
    level_shuffle_coin_world        : LevelShuffleCoinWorld
    level_shuffle_cannons           : LevelShuffleCannons
    level_shuffle_plando            : LevelShufflePlando
    level_shuffle_remove            : LevelShuffleRemove


    enemies_shuffle : EnemieShuffle

    entrance_randomizer : EntranceRandomizer

    # default, needed to add
    start_inventory_from_pool : StartInventoryPool


# If we want to group our options by similar type, we can do so as well. This looks nice on the website.
option_groups = [
    OptionGroup(
        "Locations",
        [
            ShortcutSanity,
            LevelCompletion,
            HintMovieSanity,
            StarcoinSanity,
            IncludeNumberInventoryItems,
            WorldCompPriority,
        ],
    ),
    OptionGroup(
        "Items",
        [
            RandomizePowerups,
            RandomizeAbilities,
            AbilitiesIncluded,
            RandomizeLevelElements,
            LevelElementsIncluded,
            RandomizeEnemies,
            EnemiesIncluded,
            RandomizeProgressives
        ],
    ),
    OptionGroup(
        "Clear condition",
        [
            AlternativeGoal,
            GoalStarcoinRequirement,
            GoalWorldRequirement,
            GoalLevelRequirement,
        ],
    ),
    OptionGroup(
        "Logic",
        [
            LogicDifficulty,
            LogicOutsidePowerups,
            StartingWorld,
            StarcoinRequirementWorldUnlock,
            World9UnlockCondition,
            HintMovieShopPriceLogic,
            ExcludedWorlds,
            WorldUnlock,
            LevelUnlock,
            ImportantEarlyItems,
        ]
    ),
    OptionGroup(
        "Filler and Traps",
        [
            FillerItems,
            TrapItems,
            TrapChance,
            AmountSupportReceived,
            ModifierMultiplierPercentage,
            PercentageFillerForcedLocal,
        ]
    ),
    OptionGroup(
        "Cosmetic Shuffle",
        [
            MusicShuffle,
            BackgroundShuffle,
            PalletShuffle,
            TileSheetShuffle,
            EntranceRandomizer,

        ],
    ),
    OptionGroup(
        "Level Shuffle",
        [
            LevelShuffle,
            LevelShufflePlando,
            LevelShuffleCoinWorld,
            LevelShuffleCannons,
            LevelShuffleEnemyAmbushes,
            LevelShuffleBossLock,
            LevelShuffleRemove,
        ],
    ),
    OptionGroup(
        "DeathLink",
        [
            DeathLink,
            DeathLinkGroup,
            DeathLinkAmnesty,
            DeathLinkGrace,
        ],
    ),
            OptionGroup(
        "Other",
        [
            StarCoinCollectImmediately,
            StarCoinShopMultiplier,
            HintHintMovies,
            InventoryItemHintsPercentageChance,
        ],
    ),
]

option_presets = {}

def adjust_options(world : "NSMBWworld"): # cannot type check because circular imports : NSMBWworld
    # TODO Fix this issue
    if (world.options.level_completion.value + world.options.starcoin_sanity.value <= 0) and (len(world.multiworld.player_ids) == 1):
        raise OptionError(f"(NSMBW generation error) Turn on at least one of level_completion or starcoin_sanity when generation alone")

    for key_name in world.options.randomize_progressives.value.keys():
        if world.options.randomize_progressives.value[key_name] > PROGRESSIVE[key_name]:
            world.options.randomize_progressives.value[key_name] = PROGRESSIVE[key_name]
            print(f"(NSMBW warning) For randomize_progressives you had {key_name} too high, lowered to allowed maximum {PROGRESSIVE[key_name]}")


    # This section tests if to many location options are turned off and tries to compensate for it.
    req_start_loc = -10
    req_start_loc_max = 10
    if (world.options.hint_movie_sanity.value == False):
        #print(f"(NSMBW generation warning) Turning off hint_movie_sanity can cause fill errors with a low amount of num_starting_locations.")
        req_start_loc += 5
    if (world.options.level_completion.value == False):
            #print(f"(NSMBW generation warning) Turning off level_completion can cause fill errors with a low amount of num_starting_locations.")
            req_start_loc += 30
            req_start_loc_max += 15
    if (world.options.starcoin_sanity.value == False):
        #print(f"(NSMBW generation warning) Turning off randomize coin can cause fill errors with a low amount of num_starting_locations.")
        req_start_loc += 15
    if (world.options.shortcuts_sanity.value == ShortcutSanity.option_off):
        #print(f"(NSMBW generation warning) Turning off shortcuts_sanity can cause fill errors with a low amount of num_starting_locations.")
        req_start_loc += 5
    if 0 <= req_start_loc:
        print(f"(NSMBW generation warning) Low amount of locations detected in nsmbw, this can cause fill errors if generate alone")
        #print(f"(NSMBW generation warning) Generation determined that you have to low num_starting_locations, requires at least {req_start_loc} for a stable generation.")
        #world.options.include_starting_locations.value = min(req_start_loc, req_start_loc_max)

    if world.options.include_inventory_powerups.value >= 200:
        print(f"(NSMBW generation warning) You have include_inventory_powerups set to {world.options.include_inventory_powerups.value} which is >= 200"
              f"consider lowering this to get a more enjoyable experience.")

    # this tries to prevent num loc > num items
    if (loc := (0+
           world.options.level_completion.value * 77 +
            world.options.hint_movie_sanity.value * 65 + world.options.include_inventory_powerups.value #world comp, madatory  + 17
       ) <= 0 +
        (itm := (0 +
            world.options.randomize_powerups.value >=1) * len(POWERUP_UNLOCK) +
            len(world.options.abilites_included.value) * world.options.randomize_abilites.value +
            len(world.options.level_elements_included.value) * world.options.randomize_level_elements.value +
            len(world.options.enemies_included.value) * (world.options.randomize_enemies.value >= 1) +
            sum(world.options.randomize_progressives.value.values())
        )):
        raise OptionError(f"""(NSMBW generation error) You need to turn on more locations for NSBMW for it to be able to generate
                          you have approximately {loc} locations, {itm} items, margin {itm-loc}""")

    if ((get_settings()[nsmbw_settings].allow_gen_impactful_settings == False) and (DEBUG_MODE == False)):#and (len(world.multiworld.player_ids) >= 2):
        if world.options.include_inventory_powerups.value > 100:
            raise OptionError(f"""""(NSMBW generation error) You have more than 100 inventory powerup locations which is many and is locked by settings,
                                  if you still wish to use this, enable allow_gen_impactful_settings in your host.yaml""")
        if world.options.hint_movie_shop_price_logic.value == HintMovieShopPriceLogic.option_ordered:
            raise OptionError("(NSMBW generation error) Option ordered for HintMovieShopPriceLogic can rarely create unbeatable seeds and therefor needs to enable allow_gen_impactful_settings in your host.yaml ")

        #if world.options.logic_difficulty.value == LogicDifficulty.option_hard:
        #    raise OptionError("(NSMBW generation error) Logic difficulty set to hard without enabling allow_gen_impactful_settings in host.yaml")

        if world.options.red_coin_ring.value or world.options.oneups_sanity.value or world.options.nintynine_coin_sanity.value or world.options.roulet_block.value or world.options.block_sanity.value:
            raise OptionError("(NSMBW generation error) You have enabled a secret setting (that doesnt have logic) without allow_gen_impactful_settings in host.yaml, turn them of or enable it")

        if world.options.level_completion.value == LevelCompletion.option_false:
            raise OptionError("(NSMBW generation error) NSMBW has a lot of trubbel generating with LevelCompletion off, turn it on or enable `allow_gen_impactful_settings` in host.yaml")


    MAX_ALLOWED_BOWSER_SC = 231-10
    if world.options.goal_starcoin_unlock.value > MAX_ALLOWED_BOWSER_SC:
        world.options.goal_starcoin_unlock.value = MAX_ALLOWED_BOWSER_SC
        print(f"(NSMBW generation warning) Generation fails when star req for reaching bowser is > {MAX_ALLOWED_BOWSER_SC}, amount forcefully lowered")


    if world.options.trap_chance.value != 100:
        if len(list(Counter(world.options.filler_items.value).elements())) == 0:
            print("(NSMBW generation warning) You need to have at least one filler item.")
            world.options.filler_items.value = Counter(world.options.filler_items.default)


    if world.options.trap_chance.value != 0:
        if len(list(Counter(world.options.trap_items.value).elements())) == 0:
            print("(NSMBW generation warning) You need to have at least one trap item.")
            world.options.trap_items.value = Counter(world.options.trap_items.default)


    if world.options.hint_movie_shop_price_logic.value == HintMovieShopPriceLogic.option_progressive:
        print(f"(NSMBW generation warning) Option progressive for hint_movie_shop_price_logic is not implemented, setting to default instead.") # raise OptionError
        world.options.hint_movie_shop_price_logic.value = HintMovieShopPriceLogic.default


    if world.options.alternative_goal.value == AlternativeGoal.option_hintmovies:
        if not world.options.hint_movie_sanity.value:
            raise OptionError(f"(NSMBW generation error) hint_movie_sanity needs to be enabled for alternative goal hint_movies")

    if world.options.hint_movie_sanity.value and (world.options.level_shuffle.value == LevelShuffle.option_on):
        raise OptionError(f"(NSMBW generation error) Due to a bug hint_movie_sanity and level_shuffle can not both be enabled")

    for world_num in range(1,9+1):
        if str(world_num) not in world.options.starcoin_requirement_world_unlock.value.keys():
            world.options.starcoin_requirement_world_unlock.value[str(world_num)] = 0

    if world.options.goal_level_unlock.value > 65:
        world.options.goal_level_unlock.value = 65
        print(f"(NSMBW generation warning) generation fails if goal_level_unlock > 65.")

    if world.options.alternative_goal.value == AlternativeGoal.option_bowser:
        if world.options.goal_level_unlock.value >= 77:
            world.options.goal_level_unlock.value = 76
            print(f"(NSMBW generation warning) Cannot set goal_level_unlock to 77 levels with alternative goal bowser.")


    if world.options.block_sanity.value in [BlockSanity.option_powerup_blocks or BlockSanity.option_brick_blocks]:
        raise OptionError("(NSMBW generation error) block_sanity does not currently support your enabled mode")


    if world.options.entrance_randomizer.value == EntranceRandomizer.option_on:
        if world.options.level_unlock.value != LevelUnlock.option_all_unlocked:
            world.options.level_unlock.value = LevelUnlock.option_all_unlocked
            print("(NSMBW generation warning) entrance_randomizer require level_unlock set to all_unlocked")
        if world.options.world_unlock.value != WorldUnlock.option_unlocked:
            world.options.world_unlock.value = WorldUnlock.option_unlocked
            print("(NSMBW generation warning) entrance_randomizer require world_unlock set to unlocked")


    if world.options.level_shuffle_coin_world.value == False:
        world.options.level_shuffle_remove.value.extend(
            reversed([name_base(10, i) for i in range(1,5+1)])
        )

    if len(world.options.excluded_worlds.value) >= 9:
        raise OptionError(f"(NSMBW generation error) Cannot generate with >= 9 excluded worlds")
    elif len(world.options.excluded_worlds.value) >= 5:
        print(f"(NSMBW generation warning) Generation failures likely with > 4 excluded worlds")
    for world_name in world.options.excluded_worlds.value:
        assert world_name in ExcludedWorlds.valid_keys, "invalid key in excluded_worlds"
        world_num : int = int(world_name[-1])
        world.options.level_shuffle_plando.value.update(
            {name_base(world_num,level_num) : name_base(world_num,level_num) for level_num in range(1,LEVELS_PER_WORLD[world_num-1]+1)}
        )
        world.options.exclude_locations.value.update(
            loc for loc in sorted(world.location_name_groups[f"World{world_num} Everything"])
        )


    for i in range(min(5, len(world.options.level_shuffle_remove.value))):
        world.options.level_shuffle_plando.value.update({
            f"Coin-{i+1}" : world.options.level_shuffle_remove.value[i]
        })


    if not world.options.level_shuffle_cannons.value:
        for i in range(1,6+1):
            world.options.level_shuffle_plando.value.update({
                name_base(11, i) : name_base(11,i)
            })

    secret_exit_names: List[str] = list()
    for secret_exit_ in SECRET_EXIT:
        secret_exit_names.append(name_base(secret_exit_.world, secret_exit_.level))

    for key, value in world.options.level_shuffle_plando.value.items():
        if (key not in LEVEL_NAMES) or (value not in LEVEL_NAMES):
            raise OptionError(f"(NSMBW generation Error) Invalid plando {key}:{value}, either key or value doesnt exist")
        if (key in secret_exit_names) ^ (value in secret_exit_names):
            raise OptionError(f"(NSMBW generation Error) Invalid plando {key}:{value}, secret exits needs to be plandoed to secret exits")

    if len(world.options.level_shuffle_plando.value.values()) != len(set(world.options.level_shuffle_plando.value.values())):
        raise OptionError(f"(NSMBW generation Error) Dublicate values in level_shuffle_plando")

    if world.options.world_unlock.value == WorldUnlock.option_progressive:
        world.options.starting_world.value = StartingWorld.option_world1

    world.options.starcoin_requirement_world_unlock.value[str(world.options.starting_world.value)] = 0


    if len({ITEM.ABILITIES.SpinJump.value, ITEM.ABILITIES.Jump.value} - world.options.abilites_included.value) == 0:
        world.options.abilites_included.value -= {world.random.choice([ITEM.ABILITIES.Jump, ITEM.ABILITIES.SpinJump])}

    from .items import extra_start_items
    if world.options.level_shuffle.value in [LevelShuffle.option_off, LevelShuffle.option_off_respect_plando]:
        world.options.abilites_included.value       -= extra_start_items[world.options.starting_world.value]
        world.options.level_elements_included.value -= extra_start_items[world.options.starting_world.value]



