from __future__ import annotations

from BaseClasses import Item, ItemClassification, CollectionState, MultiWorld, Location, LocationProgressType
from .Common import *
from .options import RandomizePowerups, ShortcutSanity, EntranceRandomizer, WorldUnlock, LevelShuffle, ExcludedWorlds, \
    RandomizeEnemies

if TYPE_CHECKING:
    from .world import NSMBWworld

# Every item must have a unique integer ID associated with it.
# We will have a lookup from item name to ID here that, in world.py, we will import and bind to the world class.
# Even if an item doesn't exist on specific options, it must be present in this lookup.
ITEM_NAME_TO_ID = {
    ITEM.StarCoin : 101,
    ITEM.ProgressiveWorld : 104,
    ITEM.GlitchedLogic : 199
}
ITEM_NAME_GROUPS : Dict[str, Set[str]] = {}

# Items should have a defined default classification.
# In our case, we will make a dictionary from item name to classification.
DEFAULT_ITEM_CLASSIFICATIONS = {
    ITEM.StarCoin : ItemClassification.progression_deprioritized_skip_balancing, #77 x 3 st
    ITEM.ProgressiveWorld: ItemClassification.progression,
    ITEM.GlitchedLogic : ItemClassification.progression,
}

important_enemies = {
    ITEM.ENEMIES.Koopa.value,
    ITEM.ENEMIES.BuzzyBeatle.value,
    ITEM.ENEMIES.BulletBill.value,
    ITEM.ENEMIES.Broozer.value,
    ITEM.ENEMIES.Swoop.value,
    ITEM.ENEMIES.Wiggler.value,
    ITEM.ENEMIES.Bom_omb.value,
    ITEM.ENEMIES.Spike.value,
}

important_items = {ITEM.ABILITIES.Jump, ITEM.ABILITIES.Run, ITEM.LEVELELEMENTS.Pipe,
                   ITEM.ABILITIES.ButtonDown, ITEM.ABILITIES.ButtonUp, ITEM.POWERUP.Super_Mushroom,
                   ITEM.ABILITIES.ButtonLeft, ITEM.ABILITIES.ButtonRight}

for i in range(1,9+1):
    ITEM_NAME_TO_ID.update({name_world_unlock(i) : 200 + i})
    DEFAULT_ITEM_CLASSIFICATIONS.update({name_world_unlock(i) : ItemClassification.progression})
ITEM_NAME_GROUPS.update({ITEM.Groups.Worlds.value : set(name_world_unlock(i) for i in range(1,9+1))})

nicks : List[Tuple[str,str]] = [
    ("spin", ITEM.ABILITIES.SpinJump.value),
    ("mushroom", ITEM.POWERUP.Super_Mushroom.value),
    ("Proppeller", ITEM.POWERUP.Propeller_Mushroom.value),
    ("Mini", ITEM.POWERUP.Mini_Mushroom.value),
    ("Fire", ITEM.POWERUP.Fire_Flower.value),
    ("Ice", ITEM.POWERUP.Ice_Flower.value),
    ("Penguin", ITEM.POWERUP.Penguin_Suit.value),
]
for world_num in range(1,8+1):
    nicks.append((f"World{world_num}", name_world_unlock(world_num)))

for nick in nicks:
    ITEM_NAME_GROUPS.update({nick[0]: {nick[1]}})


for i, movement_unlock in enumerate(UNLOCKS):
    ITEM_NAME_TO_ID.update({movement_unlock : 301 + i})
    if movement_unlock in important_items:
        DEFAULT_ITEM_CLASSIFICATIONS.update({movement_unlock : ItemClassification.progression | ItemClassification.useful})
    else:
        DEFAULT_ITEM_CLASSIFICATIONS.update({movement_unlock : ItemClassification.progression})

for i, enemie in enumerate(ENEMIES):
    if enemie in important_enemies:
        DEFAULT_ITEM_CLASSIFICATIONS.update({enemie: ItemClassification.progression | ItemClassification.trap})
    else:
        DEFAULT_ITEM_CLASSIFICATIONS.update({enemie: ItemClassification.trap})

ITEM_NAME_GROUPS.update({
    "Abilities" : set(ABILITIES),
    "Level elements" : set(LEVEL_ELEMENTS),
    "Enemies" : set(ENEMIES),
    ITEM.Groups.Unlocks.value : set(UNLOCKS)
})

useless_unlocks = [
    ITEM.LEVELELEMENTS.CheckPoint,
    ITEM.LEVELELEMENTS.GlowBlock,
    ITEM.LEVELELEMENTS.IceBlock,
]

for unlock in useless_unlocks:
    DEFAULT_ITEM_CLASSIFICATIONS.update({
        unlock : ItemClassification.useful
    })

for i, trap in enumerate(TRAPS):
    ITEM_NAME_TO_ID.update({trap : 401 + i})
    DEFAULT_ITEM_CLASSIFICATIONS.update({trap : ItemClassification.trap})
ITEM_NAME_GROUPS.update({"Traps" : set(TRAPS)})


for i, filler in enumerate(FILLER):
    ITEM_NAME_TO_ID.update({filler : 501 + i})
    DEFAULT_ITEM_CLASSIFICATIONS.update({filler : ItemClassification.filler})
ITEM_NAME_GROUPS.update({"Fillers" : set(FILLER)})

for i, unique in enumerate(UNIQUE):
    ITEM_NAME_TO_ID.update({unique : 801 + i})
    DEFAULT_ITEM_CLASSIFICATIONS.update({unique : ItemClassification.filler})
ITEM_NAME_GROUPS.update({"UNIQUE" : set(UNIQUE)})


DEFAULT_ITEM_CLASSIFICATIONS.update({
    #ITEM.FILLER.SuperSpeed: ItemClassification.useful,
    #ITEM.FILLER.ToadHouse: ItemClassification.useful
})

for i, this_powerup_unlock in enumerate(POWERUP_UNLOCK):
    assert type(i) == int
    ITEM_NAME_TO_ID.update({this_powerup_unlock : 601 + i})
    if this_powerup_unlock in important_items:
        DEFAULT_ITEM_CLASSIFICATIONS.update({this_powerup_unlock : ItemClassification.progression | ItemClassification.useful})
    else:
        DEFAULT_ITEM_CLASSIFICATIONS.update({this_powerup_unlock : ItemClassification.progression})
ITEM_NAME_GROUPS.update({ITEM.Groups.Powerups.value : set(POWERUP_UNLOCK)})

for i, secret_exit in enumerate(SECRET_EXIT):
    ITEM_NAME_TO_ID.update({name_secret_item(secret_exit): 700 + i + 1})
    DEFAULT_ITEM_CLASSIFICATIONS.update({name_secret_item(secret_exit): ItemClassification.progression})

ITEM_NAME_GROUPS.update({"Secret exits" : set(name_secret_item(secret_exit) for secret_exit in SECRET_EXIT)})

for i, key in enumerate(PROGRESSIVE.keys()):
    ITEM_NAME_TO_ID.update({key : 900 + i + 1})
    DEFAULT_ITEM_CLASSIFICATIONS.update({key: ItemClassification.useful})

DEFAULT_ITEM_CLASSIFICATIONS.update({
    #ITEM.PROGRESSIVE.LevelTime: ItemClassification.progression,
})
ITEM_NAME_GROUPS.update({"Progressives" : set(PROGRESSIVE.keys())})


ITEM_NAME_GROUPS.update({"Progression" : set([item[0] for item in DEFAULT_ITEM_CLASSIFICATIONS.items()
                                              if item[1] == ItemClassification.progression])})
ITEM_NAME_GROUPS.update({"Useful" : set([item[0] for item in DEFAULT_ITEM_CLASSIFICATIONS.items()
                                              if item[1] == ItemClassification.useful])})
ITEM_NAME_GROUPS.update({"Progression Useful" : set([item[0] for item in DEFAULT_ITEM_CLASSIFICATIONS.items()
                                              if item[1] == ItemClassification.progression | ItemClassification.useful])})
ITEM_NAME_GROUPS.update({"Filler" : set([item[0] for item in DEFAULT_ITEM_CLASSIFICATIONS.items()
                                              if item[1] == ItemClassification.filler])})
ITEM_NAME_GROUPS.update({"Trap" : set([item[0] for item in DEFAULT_ITEM_CLASSIFICATIONS.items()
                                              if item[1] == ItemClassification.trap])})


class NSMBWItem(Item):
    game = game_name


def get_random_filler_item_name(world: NSMBWworld) -> str:
    # IMPORTANT: Whenever you need to use a random generator, you must use world.random.
    # This ensures that generating with the same generator seed twice yields the same output.
    # DO NOT use a bare random object from Python's built-in random module.

    # *zip(*_list) is the reverse of zip()
    _list : List[Tuple[str,int]] # converts the dict to a sorted string for determinism
    if world.random.randint(1, 100) <= world.options.trap_chance.value:
        _list = sorted(list(world.options.trap_items.value.items()))
    else:
        _list = sorted(list(world.options.filler_items.value.items()))
    item_name = str(world.random.choices(*zip(*_list), k=1)[0])

    return item_name

def create_item_with_correct_classification(world: NSMBWworld, name: str) -> NSMBWItem:

    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return NSMBWItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

pip_essen = {ITEM.LEVELELEMENTS.Pipe.value, ITEM.ABILITIES.ButtonDown.value, ITEM.ABILITIES.ButtonUp.value}
extra_start_items : Dict[int,set]= {
    1: {ITEM.LEVELELEMENTS.TiltLift.value} | pip_essen,
    2: {ITEM.ABILITIES.Jump.value, ITEM.LEVELELEMENTS.SandPillar.value, ITEM.LEVELELEMENTS.Lift.value} | pip_essen,
    3: {ITEM.LEVELELEMENTS.Pipe.value},
    4 : {ITEM.ABILITIES.Swim.value}  | pip_essen,
    5 : {ITEM.ABILITIES.Climb.value, ITEM.ABILITIES.Swim.value} | pip_essen,
    6: {ITEM.ABILITIES.Swim.value} | pip_essen,
    7: {ITEM.ABILITIES.Swim.value} | pip_essen,
    8 : {ITEM.ABILITIES.Run.value, ITEM.ABILITIES.ButtonLeft.value, ITEM.ABILITIES.Jump.value} | pip_essen
}

def precollect_items(world: NSMBWworld) -> None:
    excluded_items : Set[str] = set()
    match world.options.world_unlock.value:
        case WorldUnlock.option_progressive:
            excluded_items.add(ITEM.ProgressiveWorld)
        case WorldUnlock.option_single:
            excluded_items.add(name_world_unlock(world.options.starting_world.value))
        case WorldUnlock.option_separate:
            excluded_items.add(name_world_unlock(world.options.starting_world.value))
        case WorldUnlock.option_unlocked:
            pass
        case _:
            raise ValueError

    for _item in sorted(list(excluded_items)):
        world.push_precollected(world.create_item(_item))

# With those two helper functions defined, let's now get to actually creating and submitting our itempool.
def create_all_items(world: NSMBWworld) -> None:
    excluded_items : set = set()


    itempool: list[Item] = []

    if world.options.starcoin_sanity.value == True:
        levels = 77
        for world_name in world.options.excluded_worlds.value:
            assert world_name in ExcludedWorlds.valid_keys, "invalid key in excluded_worlds"
            world_num: int = int(world_name[-1])
            levels -= LEVELS_PER_WORLD[world_num-1]
        for _ in range(levels*3):
            itempool.append(world.create_item(ITEM.StarCoin))

    if world.options.entrance_randomizer.value == EntranceRandomizer.option_off:

        match world.options.world_unlock.value:
            case WorldUnlock.option_single | WorldUnlock.option_separate:
                for i in range(1, 9+1):
                    if i != world.options.starting_world.value: # this needs to run here to skip generating any if starting world is 9
                        itempool.append(world.create_item(name_world_unlock(i)))
                    if (i != 9)  and (world.options.world_unlock.value == WorldUnlock.option_separate):
                        itempool.append(world.create_item(name_world_unlock(i)))
            case WorldUnlock.option_progressive:
                for _ in range(9):
                    itempool.append(world.create_item(ITEM.ProgressiveWorld))
            case WorldUnlock.option_unlocked:
                pass
            case _:
                raise ValueError
    for enemie in important_enemies:
        if world.options.randomize_enemies.value == RandomizeEnemies.option_remove:
            if enemie in world.options.enemies_included.value:
                world.options.enemies_included.value.remove(enemie)

    if world.options.randomize_abilites.value:
        for unlock in sorted(world.options.abilites_included.value):
            itempool.append(world.create_item(unlock))

    if world.options.randomize_level_elements.value:
        for unlock in sorted(world.options.level_elements_included.value):
            itempool.append(world.create_item(unlock))

    if world.options.randomize_powerups.value in [RandomizePowerups.option_on, RandomizePowerups.option_on_except_mushroom, RandomizePowerups.option_on_progressive]:
        for p_up in POWERUP_UNLOCK:
            if not ((world.options.randomize_powerups.value == RandomizePowerups.option_on_except_mushroom) and (p_up == ITEM.POWERUP.Super_Mushroom)):
                itempool.append(world.create_item(p_up))



    if world.options.shortcuts_sanity.value == ShortcutSanity.option_on:
        for secret_exit in SECRET_EXIT:
            itempool.append(world.create_item(name_secret_item(secret_exit)))

    elif world.options.shortcuts_sanity.value == ShortcutSanity.option_off:
        for secret_exit in SECRET_EXIT:
            excluded_items |= {name_secret_item(secret_exit)}
    else:
        raise NotImplementedError


    if world.options.randomize_enemies.value in [RandomizeEnemies.option_add, RandomizeEnemies.option_remove]:
        for enemies in sorted(world.options.enemies_included.value & important_enemies):
            itempool.append(world.create_item(enemies))

    for _key, _value in world.options.randomize_progressives.value.items():
        assert type(_value) == int
        for _ in range(_value):
            itempool.append(world.create_item(_key))

    # handle important items
    itempool_names = []
    for item in itempool:
        itempool_names.append(item.name)

    if world.options.important_early_items:
        for item in important_items:
            assert item in ITEM_NAME_TO_ID.keys(), f"Invalid item name {item} in important_items"
            if item in itempool_names:
                world.multiworld.early_items[world.player][item] = 1

    unique_filler = set()

    if True:
        unique_filler |= set(UNIQUE)

    if world.options.randomize_enemies.value in [RandomizeEnemies.option_add, RandomizeEnemies.option_remove]:
        for enemie in world.options.enemies_included.value:
            if enemie in important_enemies:
                continue
            unique_filler.add(enemie)

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    if needed_number_of_filler_items >= len(unique_filler):
        for unq_fill in sorted(unique_filler):
            itempool.append(world.create_item(unq_fill))
    else:
        _choice = world.random.choices(sorted(unique_filler), k= needed_number_of_filler_items)
        for unq_fill in sorted(unique_filler):
            if unq_fill in _choice:
                itempool.append(world.create_item(unq_fill))
            else:
                excluded_items.add(unq_fill)

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    assert needed_number_of_filler_items >= 0, f"More items ({number_of_items}) than locations ({number_of_unfilled_locations})"
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    assert len(itempool) == number_of_unfilled_locations, f"Failed in filling itempool ({len(itempool)}) with filler items with unfilled locations ({number_of_unfilled_locations})"

    #fill_filler(world, itempool)

    world.multiworld.itempool += itempool


    for _item in sorted(list(excluded_items)):
        world.push_precollected(world.create_item(_item))

def fill_filler(world : "NSMBWworld", local_itempool):
    if world.multiworld.players == 1:
        return

    if world.options.percentage_filler_forced_local.value == 0:
        return

    # code inspired by tunic implementation
    sphere_one_locs = world.multiworld.get_reachable_locations(CollectionState(world.multiworld), world.player)
    local_locations: List[Location] = [
        loc for loc in world.multiworld.get_unfilled_locations(world.player)
        if (loc not in sphere_one_locs) and (loc.progress_type != LocationProgressType.PRIORITY)
    ]

    local_fillers: List[Item] = [
        itm for itm in local_itempool
        if (itm.name in (FILLER + TRAPS))
           and itm.player == world.player
           and itm.location is None
    ]

    amount = min(len(local_fillers), len(local_fillers))
    world.random.shuffle(local_fillers)
    world.random.shuffle(local_locations)
    local_locations.sort(key=(lambda loc : loc == LocationProgressType.EXCLUDED) )
    for _ in range(round(amount * world.options.percentage_filler_forced_local.value / 100)):
        if not (len(local_locations) > 1) and (len(local_fillers) > 1):
            break
        _item = local_fillers.pop()
        _location = local_locations.pop()

        _location.place_locked_item(_item)

    for i in reversed(range(len(local_itempool))):
        if local_itempool[i].location is None:
            continue
        if local_itempool[i].player != world.player:
            continue
        local_itempool.pop(i)

def sort_items(cls, multiworld: MultiWorld, progitempool: list[Item]):
    #taken from sms ap : https://github.com/Joshark/archipelago-sms/blob/20cc30b58613ee28a7fe3dd4143f96c33fdadf72/worlds/sms/__init__.py#L245

    # Credit to @Mysteryem for this hook and the sort_fuc.
    game_players = multiworld.get_game_players(cls.game)
    # Get all player IDs that require either corona mountain shines to complete their goal or have blue coins
    nsmbw_excessive_prog_items = {player for player in game_players
                                if multiworld.worlds[player].options.starcoin_sanity.value}


    # Get the player IDs of those that are using minimal accessibility.
    nsmbw_minimal_players = {player for player in game_players
                           if multiworld.worlds[player].options.accessibility == "minimal"}

    def sort_func(item: Item):
        # Credit once again for @Mysteryem for this function AND very nice description
        if item.player in nsmbw_excessive_prog_items and item.name in [ITEM.StarCoin]:
            if item.player in nsmbw_minimal_players:
                # For minimal players, place goal macguffins first. This helps prevent fill from dumping logically
                # relevant items into unreachable locations and reducing the number of reachable locations to fewer
                # than the number of items remaining to be placed.
                #
                # Placing only the non-required goal macguffins first or slightly more than the number of
                # non-required goal macguffins first was also tried, but placing all goal macguffins first seems to
                # give fill the best chance of succeeding.
                #
                # All shine sprites and blue coins are given the *deprioritized* classification for minimal players,
                # which avoids them being placed on priority locations, which would otherwise occur due to them
                # being sorted to be placed first. They also skip progression balancing in larger multiworlds.
                return 1
            else:
                # For non-minimal players, place goal macguffins last. The helps prevent fill from filling most/all
                # reachable locations with the goal macguffins that are only required for the goal.
                return -1
        else:
            # Python sorting is stable, so this will leave everything else in its original order.
            return 0

    progitempool.sort(key=sort_func)

