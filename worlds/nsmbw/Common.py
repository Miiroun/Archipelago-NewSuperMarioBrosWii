from __future__ import annotations

import math
from enum import StrEnum, Enum
from typing import *

from .Utils import *
from Utils import *
import Utils


game_name = "NSMBW"
nsmbw_settings = "nsmbw_settings"

LEVELS_PER_WORLD = [8, 8, 8, 9, 8, 9, 9, 10, 8, 5, 6] #1-8, 9, coin, cannons
WORLD_COUNT = len(LEVELS_PER_WORLD)


HINTMOVIE_COUNT = 65
LEVEL_COUNT = 77


DEPRIO_HM = [2,4,5,13,28,38,39,46,47,53,57,62,65]
DEPRIO_HM += [6, 9,10, 12, 27, 37, 41, 43,51, 54, 55] # broken ?

BOSS_HEALTH_COUNT = 10


class SecretExit(NamedTuple):
    world : int
    level : int
    world_to : Optional[int] = None
    level_to : Optional[int] = None


    def __eq__(self, other : Any ):
        if not isinstance(other, SecretExit):
            return NotImplemented
        return (self.world == other.world) and (self.level == other.level)

SECRET_EXIT : List[SecretExit] = [
    SecretExit(1, 3, 11, 1),
    SecretExit(2, 4, 2,  8),
    SecretExit(2, 6, 11, 2),
    SecretExit(3, 4, 3,  5),
    SecretExit(3, 5, 0,  0),
    SecretExit(3, 6, 11, 3),
    SecretExit(4, 6, 4,  8),
    SecretExit(4, 7, 11, 4),
    SecretExit(5, 6, 11, 5),
    SecretExit(6, 5, 6,  8),
    SecretExit(6, 6, 11, 6),
    SecretExit(7, 7, 7,  5),
    SecretExit(7, 8, 7,  6),
    SecretExit(8, 2, 8,  7),
]

class ITEM:
    class POWERUP(StrEnum):
        Super_Mushroom = "Super Mushroom"
        Fire_Flower = "Fire Flower"
        Mini_Mushroom = "Mini Mushroom"
        Propeller_Mushroom = "Propeller Mushroom"
        Penguin_Suit = "Penguin Suit"
        Ice_Flower = "Ice Flower"

    class ABILITIES(StrEnum):
        GroundPound = "Ground Pound"
        WallJump    = "Wall Jump"
        Crouch      = "Crouch"
        Swim        = "Swim"
        Star        = "Star"
        Climb       = "Climb"
        Carry       = "Carry"
        SpinJump    = "Spin Jump"
        Jump        = "Jump"
        Run         = "Run"
        ButtonLeft      = "Button Left"
        ButtonRight     = "Button Right"
        ButtonUp        = "Button Up"
        ButtonDown      = "Button Down"
        Stomp       = "Stomp"
        TripleJump  = "Tripel Jump"
        #FencePunch  = "Fence Punch" #debatable if this should be its own item


    class LEVELELEMENTS(StrEnum):
        Pipe            = "Pipe"
        Door            = "Door"
        PSwitch         = "P-Switch"
        QuestSwitch     = "?-Switch"
        RedSwitch       = "!-Switch"
        CheckPoint      = "Check Point"
        Yoshi           = "Yoshi"
        RedCoinRing     = "Red Coin Ring"
        Spring          = "Spring"
        POWBlock        = "POW Block"
        GlowBlock       = "Glow Block"
        Lamp            = "Lamp"
        Barrel          = "Barrel"
        IceBlock        = "Iceblock"
        PropellerBLock  = "PropellerBlock"
        BouncyCloud     = "Bouncy Cloud"
        TiltLift        = "TiltLift (Motion controlled)"
        SnakeBlock      = "Snake Block"
        SpineCoaster    = "Spine Coaster"
        RotatingPinkMushroom = "Rotating Pink Mushroom"
        Raft            = "Raft"
        Lift            = "Lift"
        #IceFloe         = "Ice Floe" crash the game in 3-4
        SandPillar      = "Sand Geyser"
        LavaRock        = "Lava Rock"


    class ENEMIES(StrEnum):
        Goomba          = "Goomba"
        DryBone         = "Drybone"
        Koopa           = "Koopa"
        Spiny           = "Spiny"
        Spike           = "Spike"
        BulletBill      = "Bullet Bill"
        PiranaPlant     = "Pirana plant"
        Cannonball      = "Cannonball"
        Mechakoopa      = "Mecha-Koopa"
        HammerBro       = "HammerBro"
        Wiggler         = "Wiggler"
        Bramball        = "Bramball"
        CheepCheep      = "Cheep Cheep"
        Urchin          = "Urchin"
        LavaBubble      = "Lava Bubble"
        Pokey           = "Pokey"
        BuzzyBeatle     = "Buzzy Beatle"
        Boo             = "Boo"
        Penguin         = "Sliding Penguin"
        Goombrat        = "Goombrat"
        Foo             = "Foo"
        Broozer         = "Broozer"
        Fuzzy           = "Fuzzy"
        SpikeTop        = "Spike Top"
        FireSnake       = "Fire Snake"
        Swoop           = "Swoop"
        MontyMole       = "MontyMole"
        RockyWrench     = "RockyWrench"
        Bom_omb         = "Bob-omb"
        Blooper        = "Blooper"
        Crowber         = "Crewber"


    class TRAPS(StrEnum):
        LosePowerupTrap     = "Lose powerup trap"
        GoombaTrap          = "Goomba trap"
        DeathTrap           = "Death trap"
        TimeTrap            = "Time trap"
        RobberyTrap         = "Robbery trap"
        ShrinkTrap          = "Shrink trap"
        LiteratureTrap      = "Literature trap"
        ThrowTrap           = "Throw trap"
        ReverseControlTrap  = "Reverse Control trap"
        MovementLockTrap    = "Movement lock trap"
        SlowTrap            = "Slow Trap"
        GravityTrap         = "Gravity Trap"
        ParanoiaTrap        = "Paranoia Trap"

    class FILLER(StrEnum):
        FillInventory   = "Fill Inventory"
        OneUps          = "1-ups"
        CoinOne         = "Coin x01"
        CoinTen         = "Coin x10"
        CoinFifty       = "Coin x50"
        PowerUp         = "Random Power-up"
        SuperSpeed      = "Super Speed"
        #ToadHouse = "Toad House"
        LowGravity      = "Low Gravity"
        PowerUpGrace    = "Power-up Grace"

    class UNIQUE(StrEnum):
        GoombaExtinction = "Goomba Extinction"

    class FAKE(StrEnum):
        InventoryPow        = "InventoryPowAccessible"
        InventoryPowNoToad  = "InventoryPowAccessibleNoToad"

    class Groups(StrEnum):
        Powerups    = "Powerups"
        Unlocks     = "Unlocks"
        Abilities   = "Abilities"
        LevelElements = "Level Elements"
        Enemies        = "Enemies"
        Worlds          = "Worlds"

    class PROGRESSIVE(StrEnum):
        LevelTime                = "Progressive Leveltime"
        BossHealth          = "Decrease Boss Health"
        Startime            = "Progressive startime"
        PSwitchTime         = "Progressive P-Switch time"
        #JumpHight           = "Progressive Jump Hight" ?? to many logic implecations ?

    StarCoin        = "Star coin"
    GlitchedLogic   = "Glitched Logic"
    ProgressiveWorld = "Progressive World Unlock"


POWERUP_UNLOCK = list([c.value for c in ITEM.POWERUP])
POWERUP_COUNT = len(POWERUP_UNLOCK)
ABILITIES = list([c.value for c in ITEM.ABILITIES])
LEVEL_ELEMENTS = list([c.value for c in ITEM.LEVELELEMENTS])
ENEMIES = list([c.value for c in ITEM.ENEMIES])
UNLOCKS = ABILITIES + LEVEL_ELEMENTS + ENEMIES

TRAPS = list([c.value for c in ITEM.TRAPS])
FILLER = list([c.value for c in ITEM.FILLER])
UNIQUE = list([c.value for c in ITEM.UNIQUE])


PROGRESSIVE : Dict[str,int] = {
    ITEM.PROGRESSIVE.LevelTime.value     : 10,
    ITEM.PROGRESSIVE.BossHealth.value   : 10,
    ITEM.PROGRESSIVE.Startime.value     : 10,
    ITEM.PROGRESSIVE.PSwitchTime.value  : 10,


}

for c in ITEM.PROGRESSIVE:
    assert c.value in PROGRESSIVE.keys()

SUPPORTED_VERSIONS = ["E2", "P1", "P2"]

PLAYER_COUNT = 4

LEVELS = []
for world_num in range(1,WORLD_COUNT+1):
    for level_num in range(1, LEVELS_PER_WORLD[world_num-1]+1):
        LEVELS.append((world_num, level_num))
del world_num
del level_num

def mod_level_name(world_num : int, level_num : int) -> str:
    shift = (world_num in [7, 8])
    new_level = level_num - shift
    if (world_num, level_num) in [(3, 6), (4, 6), (5, 6), (7, 7)]:
        return "GhostHouse"
    if world_num !=9:
        if new_level == 7:
            return "Tower"
        elif new_level == 8:
            return "Castle"
        elif new_level == 9:
            return "Airship"
    return str(level_num)

def mod_world_name(world_num : int, level_num : int) -> str:
    if world_num <= 9:
        return f"{world_num}"
    elif world_num == 10:
        return "Coin"
    else:
        raise ValueError

def name_base(world_num : int, level_num : int, assert_=True) -> str:
    if assert_:
        assert_valid_level(world_num, level_num)
        if (world_num, level_num) == (0, 0):
            return "0-0"
    if world_num == 11:
        return f"{level_num}-Cannon"

    return f"{mod_world_name(world_num,level_num)}-{mod_level_name(world_num,level_num)}"

def assert_valid_level(world_num : int, level_num : int) -> None:
    assert 1 <= world_num <= WORLD_COUNT, f"world {world_num} is invalid"
    assert 1 <= level_num <= LEVELS_PER_WORLD[world_num-1], f"Level {level_num} is not valid for world {world_num}"

def name_level(world_num : int, level_num : int) -> str:
    return f"{name_base(world_num,level_num)} clear"

def name_starcoin(world_num : int, level_num : int, scnum : int) -> str:
    return f"{name_base(world_num,level_num)} Star Coin {scnum}"

def name_secret_location(secret_exit : SecretExit) -> str:
    assert secret_exit in SECRET_EXIT
    return f"{name_base(secret_exit.world,secret_exit.level)} Secret exit"

def name_secret_item(secret_exit : SecretExit) -> str:
    assert secret_exit in SECRET_EXIT
    if (secret_exit.world_to,secret_exit.level_to) != (0,0):
        return f"Path {name_base(secret_exit.world,secret_exit.level)} to {name_base(secret_exit.world_to,secret_exit.level_to)}"
    else:
        return f"Path {name_base(secret_exit.world,secret_exit.level)} to toad house"



def name_world_clear(world_num : int) ->  str:
    assert 1 <= world_num <= 7 or world_num == 9, f"world_num {world_num} is not valid"
    return f"World{world_num} clear"
def name_tower_clear(world_num : int) -> str:
    assert 1 <= world_num <= 8
    return f"World{world_num} 1/2 clear" #f"Tower{world_num}_clear" #

def name_hintmovie(i:int) -> str:
    assert 1 <= i <= HINTMOVIE_COUNT
    return f"Hintmovie {i:02}"

def name_inventory(i : int) -> str:
    assert 1 <= i <= 999, f" i: {i} is too large"
    return f"Inventory powerup {i:03}"

def name_world_unlock(world_num : int):
    assert 1 <= world_num <= 9
    if world_num != 9:
        return f"Progressive World{world_num}"
    else:
        return f"World{world_num}"


def name_1ups(world_num : int, level_num : int) -> str:
    assert_valid_level(world_num,level_num)
    return f"{name_base(world_num,level_num)} 1up"

def name_99coins(world_num : int, level_num : int) -> str:
    assert_valid_level(world_num,level_num)
    return f"{name_base(world_num,level_num)} 99 coins"

def name_red_coin_ring(world_num : int, level_num : int) -> str:
    assert_valid_level(world_num,level_num)
    return f"{name_base(world_num,level_num)} Red coin Ring"

def name_roulette(world_num : int, level_num : int) -> str:
    assert_valid_level(world_num,level_num)
    return f"{name_base(world_num,level_num)} Roulette Block"

def name_block_sanity(world_num : int, level_num : int, id : int) -> str:
    assert_valid_level(world_num,level_num)
    from .raw_rules import get_block_id
    blocks  = get_block_id(world_num, level_num)
    #return f"{name_base(world_num,level_num)} Brickblock {id : 03} {blocks[id-1].name}"
    return f"{name_base(world_num,level_num)} {blocks[id-1].name}"

def name_ambush(world_num : int, id : int) -> str:
    assert 1 <= world_num <= WORLD_COUNT, f"world {world_num} is invalid"
    assert id in [1,2,3]

    enemy_types = [
        "Goomba",
        "Sand Trap",
        "Ice Bros",
        "Porcupuffer",
        "Stalking Piranha Plant",
        "Bullet Bill",
        "Lakitu",
        "Podoboo",
    ]
    return f"{enemy_types[world_num-1]} Ambush {id}"

class ToadHouseTypes(Enum):
    Star = 0
    OneUp = 1
    Mushroom = 2

ToadhouseCountPerWorld = {
    ToadHouseTypes.Star     : [1,1,1,2,1,1,2,0],
    ToadHouseTypes.OneUp    : [0,1,1,1,1,1,1,0],
    ToadHouseTypes.Mushroom : [2,1,2,1,1,1,1,0],

}
ToadHouseTypesList = [
    ToadHouseTypes.Star,
    ToadHouseTypes.OneUp,
    ToadHouseTypes.Mushroom,
]

def name_toadhouse(world_num : int,_type : ToadHouseTypes, id : Optional[int] = None) -> str:
    suffix = ""
    if ToadhouseCountPerWorld[_type][world_num] > 1:
        suffix = f" {id}"
    match _type:
        case ToadHouseTypes.Star:
            assert id in [1,2]
            return f"World {world_num} Star House" + suffix
        case ToadHouseTypes.OneUp:
            return f"World {world_num} 1up House" + suffix
        case ToadHouseTypes.Mushroom:
            assert id in [1,2]
            return f"World {world_num} Mushroom House" + suffix
    raise Exception


def base_bijection(name : str ) -> tuple[int, int]:
    for world_num in range(1,WORLD_COUNT+1):
        for level_num in range(1,LEVELS_PER_WORLD[world_num-1]+1):
            if name_base(world_num, level_num).casefold() == name.casefold():
                return world_num, level_num
    raise ValueError(f"Level: {name} not found")

def level_bijection(name : str ) -> tuple[int, int]:
    for world_num in range(1,WORLD_COUNT+1):
        for level_num in range(1,LEVELS_PER_WORLD[world_num-1]+1):
            if name_level(world_num, level_num).casefold() == name.casefold():
                return world_num, level_num
    raise ValueError(f"Level: {name} not found")

def sc_bijection(name : str ) -> tuple[int, int, int]:
    for world_num in range(1,WORLD_COUNT+1):
        for level_num in range(1,LEVELS_PER_WORLD[world_num-1]+1):
            for sc_num in range(1,3+1):
                if name_starcoin(world_num,level_num,sc_num).casefold() == name.casefold():
                    return world_num, level_num, sc_num
    raise ValueError(f"SC: {name} not found")

def get_name_base_of_last_level_in_world(world_num : int) -> str:
    return f"{world_num}-{mod_level_name(world_num,LEVELS_PER_WORLD[world_num-1])}"


def get_time_math(world : "NSMBWworld", time : int):
    return math.ceil( (time/500) * world.options.randomize_time.value)

LEVEL_NAMES = list([name_base(*level) for level in LEVELS])

# these are used in world.shuffled_level_order
def level_name_to_pos(world_num : int, level_num : int) -> int:
    if (world_num,level_num) == (0,0):
        return -1

    pos = sum(LEVELS_PER_WORLD[:(world_num-1)]) + level_num - 1
    assert 0 <= pos < sum(LEVELS_PER_WORLD), f"pos {pos} is not valid for world {world_num} level {level_num}"
    return pos

def pos_to_level_name(pos : int) -> tuple[int, int]:
    if pos == -1:
        return 0,0

    world_sum = 0
    for world_num in range(1, WORLD_COUNT+1):
        if pos >= world_sum + LEVELS_PER_WORLD[world_num - 1]:
            world_sum += LEVELS_PER_WORLD[world_num - 1]
            continue

        level_num = pos - world_sum + 1
        assert 1 <= level_num <= LEVELS_PER_WORLD[world_num-1], f"levelnum {level_num} for world {world_num} and pos {pos} is not valid"
        return (world_num, level_num)
    raise ValueError(f"Invalid pos: {pos}")


# noinspection type-hints
def validate_level(func : Callable[Any, Tuple[int,int]]) -> Callable[Any, Tuple[int,int]]:
    def wrapper(self, *args, **kwargs):
        level = func(self, *args, **kwargs)
        if level != (0,0):
            assert_valid_level(*level)
        return level

    return wrapper

@validate_level
def level_randoed(shuffle : List[int], world_num : int, level_num : int, try_=False) -> Tuple[int, int]:
    if (world_num,level_num) == (0,0):
        return 0,0

    try:
        pos = level_name_to_pos(world_num, level_num)
        if pos == -1:
            return 0, 0
        randoed_world, randoed_level = pos_to_level_name(shuffle[pos])
        return randoed_world, randoed_level
    except Exception as e:
        if try_:
            return 0,0
        else:
            raise e

@validate_level
def level_randoed_bijection(shuffle : List[int], world_num : int, level_num : int, try_=False)-> Tuple[int, int]:
    if (world_num,level_num) == (0,0):
        return 0,0

    try:
        pos = level_name_to_pos(world_num, level_num)
        if pos == -1:
            return 0, 0
        _index = shuffle.index(pos)
        randoed_world, randoed_level = pos_to_level_name(_index)
        return randoed_world, randoed_level
    except Exception as e:
        if try_:
            return 0,0
        else:
            raise e

def secret_exit_randoed_func(shuffle : List[int], func : Callable, secret_exit : SecretExit) -> SecretExit:
    assert secret_exit in SECRET_EXIT, f"{SECRET_EXIT} is not a secret exit"
    #assert secret_exit.exit_type == 2, f"{secret_exit} should not be using this function as it's a normal level"

    randoed_level = func(shuffle, secret_exit.world, secret_exit.level)

    new_secret = SecretExit(*randoed_level, 0, 0)

    new_index  = SECRET_EXIT.index(new_secret)

    return SECRET_EXIT[new_index]


def get_level_acronym(acro : str) -> str:
    data = {
        "G" : "Gousthouse",
        "T" : "Tower",
        "C" : "Castle",
        "A" : "Airship",
    }
    try:
        return data[acro]
    except KeyError:
        return ""

