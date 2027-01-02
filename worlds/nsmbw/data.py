from rule_builder.rules import *
from rule_builder.options import OptionFilter
from .options import *
from .Common import *

if TYPE_CHECKING:
    from  .world import NSMBWworld

rule_completed_everything = Has(ITEM.StarCoin, count=231)  & Has("Victory")
# dont want to implement complex, just deprioritize

@dataclasses.dataclass()
class HasSC(Rule["NSMBWworld"], game = game_name):
    amount : int

    def __init__(self, amount : int, *varg, **kwargs):
        #super().__init__(self, *varg, **kwargs)
        self.amount = amount

    @override
    def _instantiate(self, world: "NSMBWworld") -> Rule.Resolved:
        if world.options.hint_movie_shop_price_logic.value != HintMovieShopPriceLogic.option_free:
            return Has(ITEM.StarCoin, count=resolve_field(self.amount, world, int)).resolve(world)
        else:
            return True_().resolve(world)

def specific_hintmovie_requierments() -> List:
    # info about these harvested from https:#gamefaqs.gamespot.com/wii/960544-new-super-mario-bros-wii/faqs/58584

    requierments : list = [
        #starcoin cost, level requierment, generic requierment
        [3, (1,1), True_()],   #01
        [5, (1,1), rule_completed_everything],  # 02 #find every normal goal in world1-9
        [3, (1,2), HasSC(5)],  # 03
        [3, (1,3), rule_completed_everything],  # 04 #find every normal goal in world1-9
        [5, (1,3), CanReachRegion(name_base(1,8))],  # 05
        [5, (1,8), HasSC(10)],  # 06
        [5, (1,5), HasSC(30)],  # 07
        [0, (2,1), HasSC(15)],  # 08
        [3, (2,1), HasSC(1)],  # 09
        [0, (2,2), HasSC(95)],  # 10
        [3, (2,2), HasSC(150)],  # 11
        [5, (2,3), rule_completed_everything]  ,# 12
        [5, (2,4), HasSC(20)] , # 13 #find every normal adn secret goal in world1-9
        [5, (2,5), CanReachRegion(name_base(2,8))],  # 14
        [5, (2,5), HasSC(215)],  # 15
        [10, (2,6), HasSC(25)],  # 16
        [0, (3,1), HasSC(65)] , # 17
        [3, (3,1), HasSC(35)] , # 18
        [5, (3,2), HasSC(165)] , # 19
        [5, (3,2), HasSC(190)]  ,# 20
        [0, (3,3), HasSC(140)] , # 21
        [3, (3,3), CanReachRegion(name_base(3,8))],  # 22
        [5, (3,3), HasSC(195)] , # 23
        [5, (3,6), HasSC(140)],  # 24
        [5, (3,5), HasSC(130)] , # 25
        [3, (4,1), HasSC(45)]  ,# 26
        [5, (4,2), HasSC(175)] , # 27
        [3, (4,2), rule_completed_everything],  # 28 # everything
        [0, (4,3), HasSC(125)],  # 29
        [5, (4,3), CanReachRegion(name_base(4,8))],  # 30
        [10, (4,7), HasSC(70)],  # 31
        [0, (4,4), HasSC(50)],  # 32
        [5, (4,6), HasSC(69)],  # 33
        [3, (4,8), HasSC(145)],  # 34
        [5, (5,1), HasSC(105)],  # 35
        [3, (5,3), HasSC(55)],  # 36
        [0, (5,6), HasSC(75)],  # 37
        [5, (5,6), CanReachRegion(name_base(8,8))],  # 38
        [3, (5,8), CanReachRegion(name_base(5,8))],  # 39
        [3, (6,1), HasSC(80)],  # 40
        [0, (6,2), HasSC(135)],  # 41
        [0, (6,3), HasSC(85)] , # 42
        [5, (6,3), HasSC(205)],  # 43
        [5, (6,5), HasSC(90)] , # 44
        [10, (6,6), HasSC(100)] , # 45
        [5, (6,8), CanReachRegion(name_base(9,6))],  # 46
        [5, (7,1), CanReachRegion(name_base(9,7))],  # 47
        [0, (7,3), HasSC(170)],  # 48
        [0, (7,8), HasSC(160)],  # 49
        [3, (7,7), HasSC(120)],  # 50
        [3, (7,4), HasSC(231)],  # 51
        [0, (7,9), HasSC(115)],  # 52
        [3, (8,2), CanReachRegion(name_base(8,8))],  # 53 #beat world 8 castle
        [5, (8,3), HasSC(180)],  # 54
        [0, (8,8), HasSC(110)],  # 55
        [5, (8,10), HasSC(155)],  # 56
        [5, (8,9), rule_completed_everything],  # 57 #all secret goals
        [5, (9,1), HasSC(225)],  # 58
        [5, (9,2), HasSC(220)],  # 59
        [5, (9,3), HasSC(185)],  # 60
        [5, (9,3), HasSC(210)],  # 61
        [0, (9,4), rule_completed_everything],  # 62 #all normal goals
        [5, (9,5), HasSC(230)],  # 63
        [0, (9,6), HasSC(200)],  # 64
        [3, (9,7), rule_completed_everything]  # 65 # complete everything!!!!!!!!!!!!!!!!1
    ]
    return requierments

def get_time_rule(world : "NSMBWworld", time : int) -> Rule[TWorld]:
    _amount_items_needed = get_time_math(world,time)
    _rule = Has(ITEM.PROGRESSIVE.LevelTime, count=_amount_items_needed)
    if _amount_items_needed <= 1: # should precompute so doesnt show
        _rule = True_()

    return _rule

@dataclasses.dataclass()
class TimeRule(Rule["NSMBWworld"], game = game_name):
    """custom rule"""

    time : int

    def __init__(self,time : int, *varg, **kwargs):
        #super().__init__(self, *varg, **kwargs)
        self.time = time

    @override
    def _instantiate(self, world: "NSMBWworld") -> Rule.Resolved:
        # caching_enabled only needs to be passed in when your world inherits from CachedRuleBuilderWorld
        #return get_time_rule(world, resolve_field(self.time, world, int)).resolve(world)
        return  True_().resolve(world)


@dataclasses.dataclass()
class GlitchedRule(Rule["NSMBWworld"], game = game_name):

    @override
    def _instantiate(self, world: "NSMBWworld") -> Rule.Resolved:
        if getattr(world.multiworld, "generation_is_fake", False):
            return Has(world.glitches_item_name).resolve(world)
        else:
            return False_().resolve(world)

@dataclasses.dataclass()
class AccessRedSwitch(Rule["NSMBWworld"], game = game_name):
    @override
    def _instantiate(self, world: "NSMBWworld") -> Rule.Resolved:
        return CanReachRegion(name_base(*level_randoed(world.shuffled_level_order, 3,5))).resolve(world)
# we might need to create a resolved rule, if this is instanced too late



filter_pow_on = OptionFilter(RandomizePowerups, RandomizePowerups.option_on)
filter_pow_on_prog = OptionFilter(RandomizePowerups, RandomizePowerups.option_on_progressive)
filter_pow_on_no_mus = OptionFilter(RandomizePowerups, RandomizePowerups.option_on_except_mushroom)
filter_pow_off = OptionFilter(RandomizePowerups, RandomizePowerups.option_off)
filter_pow = [filter_pow_off] #[filter_pow_on,filter_pow_on_prog,filter_pow_on_no_mus]


def has_ability(name : str):
    assert name in ABILITIES
    return Has(name) | OptionFilter(RandomizeAbilities,     False)  | False_(filtered_resolution=True, options=[OptionFilter(AbilitiesIncluded,    name, operator="contains")])

def has_element(name : str):
    assert name in LEVEL_ELEMENTS
    return Has(name) | OptionFilter(RandomizeLevelElements, False)  | False_(filtered_resolution=True, options=[OptionFilter(LevelElementsIncluded,    name, operator="contains")])

def has_enemie(name : str):
    assert name in ENEMIES
    return (Has(name) | (OptionFilter(RandomizeEnemies, RandomizeEnemies.option_remove)  | False_() | OptionFilter(RandomizeEnemies, RandomizeEnemies.option_off) | False_(filtered_resolution=True, options=[OptionFilter(EnemiesIncluded,    name, operator="contains")])))& stomp



# create rules that are true if their option filters are off or if have its item
button_right    = True_()#has_ability(ITEM.ABILITIES.ButtonRight)
button_left     = True_()#has_ability(ITEM.ABILITIES.ButtonLeft)
button_up       = True_()#has_ability(ITEM.ABILITIES.ButtonUp)
button_down     = True_()#has_ability(ITEM.ABILITIES.ButtonDown)
jump            = True_()#has_ability(ITEM.ABILITIES.Jump)
run = has_ability(ITEM.ABILITIES.Run)
stomp = has_ability(ITEM.ABILITIES.Stomp)

ground_pound = has_ability(ITEM.ABILITIES.GroundPound) & button_down
wall_jump = has_ability(ITEM.ABILITIES.WallJump) & jump
carry = has_ability(ITEM.ABILITIES.Carry)
climb = has_ability(ITEM.ABILITIES.Climb) & button_up
spin_jump = has_ability(ITEM.ABILITIES.SpinJump)
swim = has_ability(ITEM.ABILITIES.Swim) & jump
crouch = has_ability(ITEM.ABILITIES.Crouch) & button_down
#fence_punch = has_ability(ITEM.ABILITIES.FencePunch)
triple_jump = has_ability(ITEM.ABILITIES.TripelJump) & run & jump

question_switch = has_element(ITEM.LEVELELEMENTS.QuestSwitch)
p_switch = has_element(ITEM.LEVELELEMENTS.PSwitch)
red_block = has_element(ITEM.LEVELELEMENTS.RedSwitch) & AccessRedSwitch()

yoshi = has_element(ITEM.LEVELELEMENTS.Yoshi)
star = has_ability(ITEM.ABILITIES.Star)

door = has_element(ITEM.LEVELELEMENTS.Door) & button_up
pipe = has_element(ITEM.LEVELELEMENTS.Pipe)

oneups = True_()
roulette = True_()
red_coin_ring = True_()#has_element(ITEM.LEVELELEMENTS.RedCoinRing)

# simple level elements
lift  = has_element(ITEM.LEVELELEMENTS.Lift)
snake_block             = has_element(ITEM.LEVELELEMENTS.SnakeBlock)
spine_coaster           = has_element(ITEM.LEVELELEMENTS.SpineCoaster)
moving_pink_mushroom    = has_element(ITEM.LEVELELEMENTS.RotatingPinkMushroom)
moving_iceblock         = True_() # hade to remove due to crashing 3-4
raft                    = has_element(ITEM.LEVELELEMENTS.Raft)
tiltlift                  = has_element(ITEM.LEVELELEMENTS.TiltLift)


lamp                    = has_element(ITEM.LEVELELEMENTS.Lamp)
bounce_cloud            = has_element(ITEM.LEVELELEMENTS.BouncyCloud)
sand_pillar             = has_element(ITEM.LEVELELEMENTS.SandPillar)
lava_rock               = has_element(ITEM.LEVELELEMENTS.LavaRock)

POW                     = has_element(ITEM.LEVELELEMENTS.POWBlock)
spring                  = has_element(ITEM.LEVELELEMENTS.Spring)
propeller_block         = has_element(ITEM.LEVELELEMENTS.PropellerBLock)
barrel                  = has_element(ITEM.LEVELELEMENTS.Barrel)

# enemies
koopa           = has_enemie(ITEM.ENEMIES.Koopa)
buzzy_beatle    = has_enemie(ITEM.ENEMIES.BuzzyBeatle)
bullet_bill     = has_enemie(ITEM.ENEMIES.BulletBill)
broozer         = has_enemie(ITEM.ENEMIES.Broozer)
swoop           = has_enemie(ITEM.ENEMIES.Swoop)
wiggler         = has_enemie(ITEM.ENEMIES.Wiggler)
bom_omb         = has_enemie(ITEM.ENEMIES.Bom_omb)
spike           = has_enemie(ITEM.ENEMIES.Spike)

# powerups
mushroom = Has(ITEM.POWERUP.Super_Mushroom) | filter_pow | filter_pow_on_no_mus
progressive_pow_filler = mushroom | [filter_pow_on, filter_pow_on_no_mus]

propeller = (Has(ITEM.POWERUP.Propeller_Mushroom) & progressive_pow_filler & spin_jump) | filter_pow
ice = (Has(ITEM.POWERUP.Ice_Flower) & progressive_pow_filler) | filter_pow
peng = (Has(ITEM.POWERUP.Penguin_Suit) & progressive_pow_filler) | filter_pow
mini = (Has(ITEM.POWERUP.Mini_Mushroom) & progressive_pow_filler) | filter_pow
fire = (Has(ITEM.POWERUP.Fire_Flower) & progressive_pow_filler) | filter_pow

# detailed moves
carry_shell = carry & koopa
carry_block = carry & spin_jump
carry &= carry_shell & carry_block # this is temp, only until we changed all carry to either carry_shell or carry_block


#other rules
outside_powerups = [OptionFilter(LogicOutsidePowerups, True)] | GlitchedRule() # and with this rule
# these can be somewhat used in the wrong category if makes rules more clean / easier to read, and with these rules
_raw_logic_hard = OptionFilter(LogicDifficulty, LogicDifficulty.option_hard)
_raw_logic_normal = OptionFilter(LogicDifficulty, LogicDifficulty.option_normal)
_raw_logic_easy = OptionFilter(LogicDifficulty, LogicDifficulty.option_easy)

logic_very_hard = _raw_logic_hard & GlitchedRule()
logic_hard   = _raw_logic_hard | GlitchedRule()
logic_normal = _raw_logic_normal | logic_hard
# this one probably cann't be used, but I will leave it in just in case, maybe useful if OR
#logic_easy   = _raw_logic_easy | logic_normal

# more powerup stuff
ice_peng = ice | peng
fire_o = fire & outside_powerups
ice_o = ice & outside_powerups
propeller_o = propeller & outside_powerups
peng_o = peng & outside_powerups
ice_peng_o = ice_peng & outside_powerups
mini_o = mini & outside_powerups
star_o = star & outside_powerups

# Complex rules ( made of previous)
super_mario = mushroom | propeller | ice_peng | fire
max_mini = mini & run & wall_jump
oswj = run & wall_jump & (fire | ice_peng | mini)
normal_move = button_right & (jump | spin_jump) & TimeRule(100)
# button_left & button_up & button_down & jump & spin_jump & p_switch & door & pipe & TimeRule(50) #changed this to fit my current logic, can probably be cleaned up a bit

tower_rules = door & button_left & stomp
castle_rule = door & stomp

class Level(NamedTuple):
    clear : Rule
    starcoins : Tuple[Rule, Rule, Rule]
    secret_exit : Optional[Rule]  = None
    oneups : Optional[Rule]  = None
    nintynine_coins : Rule  = True_()
    amount_coins : int = 99
    red_coin_ring : Optional[Rule] = None
    roulette : Optional[Rule] = None


LevelRules : Dict[str, Level]= { # normal compleation rules
    #world 1
    "1-1"  : Level(normal_move & TimeRule(90), (propeller | (mini_o & (run | logic_hard)) | (run & ((carry_shell & koopa) | star_o | ice_peng_o) & logic_hard), pipe & button_down & (wall_jump | propeller), propeller | (logic_hard & (run | mini_o | ice_peng_o))),oneups=oneups&run, red_coin_ring=red_coin_ring & (propeller | (logic_hard & (run | mini_o | ice_peng_o)))),  # -1
    "1-2"  : Level(normal_move & pipe & button_down & tiltlift, (button_up,(pipe & button_right) & (p_switch | propeller_o), super_mario & ground_pound & POW)),  # -2
    "1-3"  : Level(normal_move, (yoshi | propeller_o | (logic_hard & ((mini_o & ground_pound) | run)), pipe & button_down &  (yoshi | propeller_o | (logic_hard & run & (ground_pound | super_mario))), yoshi | propeller_o | wall_jump | (logic_hard & ((mini_o & ground_pound) | carry_shell))), (yoshi | propeller_o | (logic_hard & ((oswj & outside_powerups) | (carry_shell & (super_mario | run)))) ) & pipe),  # -3
    "1-4"  : Level(pipe & button_down & button_up & normal_move & swim, (True_(), ice | peng_o | propeller_o | mini_o | logic_hard, ice | peng_o | logic_hard)),  # -4
    "1-5"  : Level(pipe & button_down & button_up & normal_move & spin_jump, (climb, True_(), True_())),  # -5
    "1-6"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), run | (mini_o | (star_o & logic_hard)) | (propeller & (climb | outside_powerups)))),  # -6
    "1-Tower"  : Level(pipe & button_down & button_up & normal_move &tower_rules, (True_(), wall_jump | propeller_o, True_()), red_coin_ring=red_coin_ring, roulette=roulette),  # -7 1-Tower
    "1-Castle"  : Level(pipe & button_down & button_up & normal_move & castle_rule & TimeRule(200), (True_(), True_(), propeller_o | (wall_jump & p_switch))),  # -8 1-Castle

    # World 2
    "2-1"  : Level(normal_move & jump & sand_pillar, (True_(), True_(), (carry_shell & koopa) | propeller_o | mini_o)),  # -1
    "2-2"  : Level(normal_move & pipe & button_down & button_up & jump & (lift | propeller_o), ((p_switch | (ground_pound & super_mario)) & lift , climb & ((carry_block & POW) | propeller_o | logic_hard), mini & wall_jump & lift & (carry | ground_pound))),  # -2
    "2-3"  : Level(normal_move & pipe& button_down & button_up, (True_(), True_(), (run | propeller_o | mini_o | (star & logic_hard)) )),  # -3
    "2-4"  : Level(normal_move & (lamp | logic_hard) & pipe & button_down & button_up & (climb | (propeller_o | (mini_o & wall_jump)) | (logic_hard & wall_jump & run & super_mario)), (climb , propeller , (propeller | (mini_o & wall_jump))), propeller & (wall_jump | run)),  # -4 # this was orignaly propeller_o for sc2, sc3 and secret exit, but locations must be accessible independent of setting, so changed it to just propeller_o
    "2-5"  : Level(pipe & button_down & button_up & normal_move & sand_pillar, (True_(), yoshi | (carry_shell & koopa) | propeller_o | (wall_jump & (mini_o | run | super_mario)) | (logic_hard & ice_peng_o), True_()), oneups=oneups),  # -5
    "2-6"  : Level(pipe & button_down & button_up & normal_move & moving_pink_mushroom, (True_(), (carry_block & propeller_block) | propeller | mini_o, True_()), propeller | (mini_o & logic_hard)),  # -6
    "2-Tower"  : Level(pipe & button_down & button_up & normal_move & tower_rules, (True_(), True_(), True_())),  # -7 2-Tower
    "2-Castle"  : Level(pipe & button_down & button_up & normal_move & castle_rule & ((p_switch) | ((ice | peng_o) & carry) | (peng_o & crouch)), (True_(), (super_mario & wall_jump) | propeller_o, p_switch | ((ice | peng_o) & carry))),  # -8 2-Castle

      # world 3
    "3-1"  : Level(normal_move & pipe, ((peng & crouch) | logic_hard, True_(), (peng & crouch) | (carry_block & logic_hard))),  # -1
    "3-2"  : Level(normal_move, (bullet_bill | propeller_o | mini_o, pipe & ( (((wall_jump & logic_normal) | yoshi)& bullet_bill) | propeller_o), True_())),  # -2
    "3-3"  : Level(normal_move & pipe & button_down & button_up & moving_iceblock, ((swim | mini_o | ((propeller_o | (peng & crouch)) & logic_hard) ) , True_(), ((carry_block & barrel) | propeller_o | (wall_jump & logic_hard)) )),  # -3
    "3-4"  : Level(normal_move & pipe & button_down & moving_iceblock & (red_block | (logic_very_hard & run & peng)), (True_(), True_(), True_()),normal_move & pipe),  # -4
    "3-5"  : Level(pipe & button_down & button_up & normal_move & (moving_pink_mushroom | (propeller_o & logic_hard)), (True_(), red_block, red_block), red_block),  # -5
    "3-GhostHouse"  : Level(pipe & button_down & button_up & normal_move & door & (climb | (propeller_o & wall_jump) | (oswj & logic_hard & outside_powerups)), (True_(), True_(), True_()),True_()),  #-6    # 3-GhostHousehosthouse
    "3-Tower"  : Level(pipe & button_down & button_up & normal_move&tower_rules, (True_(), carry_block, wall_jump | propeller_o)),  # -7 3-Tower
    "3-Castle"  : Level(pipe & button_down & button_up & normal_move & castle_rule & snake_block, (True_(), True_(), True_())),  # -8 3-Castle

    # world 4
    "4-1"  : Level(normal_move & swim & pipe& button_down & button_up, (ice_o | peng | propeller_o | (mini_o & (run | logic_hard)) | carry, ice_o | peng | propeller_o | mini_o | (logic_hard & wall_jump & run & ground_pound), peng | ice_o | mini_o | propeller_o | logic_hard)),  # -1
    "4-2"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), True_())),  # -2
    "4-3"  : Level(pipe & button_down & button_up & normal_move, (True_(), mini | propeller_o | (peng & crouch & (run | logic_hard)) | (swim & (super_mario | run | (star & logic_hard))), swim & mini)),  # -3
    "4-4"  : Level(pipe & button_down & button_up & normal_move & swim, ((peng | ice_o | propeller_o | mini_o) & p_switch, True_(), True_())),  # -4
    "4-5"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), True_())),  # -5
    "4-GhostHouse"  : Level(pipe & button_down & button_up & normal_move & door & (p_switch | (peng_o & crouch) | (ice_peng_o & carry_block)), (True_(), True_(), True_()), True_()),  # -6 4-GhostHouse
    "4-Tower"  : Level(normal_move & tower_rules, (True_(), True_(), True_()), True_()),  # -7 4-Tower
    "4-Castle"  : Level(pipe & button_down & button_up & normal_move & swim & castle_rule & climb, (True_(), True_(), True_())),  # -8 4-Castle
    "4-Airship"  : Level(pipe & button_down & button_up & normal_move & spin_jump &((carry_block & propeller_block) | propeller_o | (logic_hard & wall_jump & (super_mario | (mini_o & ground_pound)))) & door, (True_(), (carry & ground_pound) | (logic_hard & wall_jump & (ground_pound | (carry & (ice | peng_o)) | (peng_o & crouch))), True_())),  # -9 4-Airship
# world 5
    "5-1"  : Level(normal_move & (climb | propeller_o) & pipe, (super_mario & ground_pound, swim | mini_o, ((swim | mini_o) & climb) | propeller_o | (logic_hard & climb & run & (carry | ground_pound)))),  # -1
    "5-2"  : Level(pipe & button_down & button_up & normal_move, ((POW & (ground_pound | carry_block)) | wiggler | propeller_o, button_left | (crouch & logic_hard), (carry_block & propeller_block) | propeller_o | (max_mini & logic_hard & outside_powerups))),  # -2
    "5-3"  : Level(pipe & button_down & button_up & normal_move, (True_(), carry |((peng_o & crouch) & logic_hard), True_())),  # -3
    "5-4"  : Level(normal_move & pipe & button_down & button_up & raft, (logic_hard | super_mario | run, ((logic_hard | carry_block) & POW) | propeller_o, carry_shell & bom_omb)),  # -4
    "5-5"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), carry_block & POW)),  # -5
    "5-GhostHouse"  : Level(normal_move & door & ((question_switch & carry_block) | logic_normal), (True_(), True_(), True_() ), True_() ),  # -6 5-GhostHousehosthouse
    "5-Tower"  : Level(pipe & button_down & button_up & normal_move& tower_rules & (((carry | (wall_jump & logic_normal))& spring) | propeller_o), (True_(), True_(), super_mario)),  # -7 5-Tower
    "5-Castle"  : Level(pipe & button_down & button_up & normal_move & castle_rule & TimeRule(150), (wall_jump | propeller | (logic_hard & carry & (ice | peng_o)), True_(), True_())),  # -8 5-Castle
# world 6
    "6-1"  : Level(normal_move & climb, ((spin_jump & logic_hard) | propeller_o | mini_o | spike, True_(), ((logic_hard | ice | peng_o) & bullet_bill) | propeller_o)),  # -1
    "6-2"  : Level(normal_move & pipe & button_down & button_up & (swim | run | logic_normal), ((carry_shell&buzzy_beatle) | (peng_o & crouch), ((logic_hard | ice | peng_o) & swoop & spring) | propeller_o, super_mario | p_switch)),  # -2
    "6-3"  : Level(normal_move & pipe & button_down & button_up & ((swim & question_switch) | (wall_jump & (propeller_o | (logic_hard & ice_peng_o & run)))) & (logic_hard | super_mario | run | spin_jump),(True_(), True_(), (wall_jump & fire) | propeller_o | (logic_hard & ice_peng_o & run & carry))), # 6-3
    "6-4"  : Level(pipe & button_down & button_up & normal_move, ((yoshi & (run | spin_jump)) | propeller| (logic_hard & carry_shell), ((yoshi & (run | spin_jump)) | propeller | ((max_mini | (oswj & logic_hard)) & outside_powerups)), ((yoshi & (run | spin_jump)) | propeller | wall_jump))),  # -4
    "6-5"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), climb & ((carry_block & propeller_block) | propeller_o)), climb),  # -5
    "6-6"  : Level(pipe & button_down & button_up & normal_move & ((question_switch & raft) | (logic_hard & swim)) , (True_(), logic_normal | (carry_block & spring) | propeller_o, logic_normal | (carry_block & propeller_block) | propeller_o),True_()),  # -6
    "6-Tower"  : Level(pipe & button_down & button_up & normal_move&tower_rules, (True_(), wall_jump | propeller_o, wall_jump | propeller_o)),  # -7 6-Tower
    "6-Castle"  : Level(pipe & button_down & button_up & normal_move& castle_rule, (True_(), True_(), True_())),  # -8 6-Castle
    "6-Airship"  : Level(pipe & button_down & button_up & normal_move & spin_jump, (ground_pound  | (logic_hard & ((peng_o & crouch & wall_jump) | (carry & (ice | peng_o)))), ground_pound , ground_pound  | (logic_hard & peng_o & crouch))),  # -9 6-Airship
# world 7
    "7-1"  : Level(normal_move & pipe& button_down & button_up, (wall_jump | propeller_o, True_(), True_())),  # -1
    "7-2"  : Level(pipe & button_down & button_up & normal_move & (swim | (propeller_o & logic_normal)), (ground_pound | (logic_hard & swim & (ice_peng_o & carry) | (peng_o & crouch)), swim, True_())),  # -2
    "7-3"  : Level(pipe & button_down & button_up & normal_move, (True_(), climb & p_switch | (climb & propeller_o), True_()) ),  # -3
    "7-4"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), bullet_bill | propeller_o)),  # -4
    "7-5"  : Level(pipe & button_down & button_up & normal_move & spin_jump & lift, (True_(), propeller | p_switch, True_())),  # -5
    "7-6"  : Level(pipe & button_down & button_up & normal_move, (True_(), True_(), True_()), True_()),  # -6
    "7-GhostHouse"  : Level(pipe & button_down & button_up & normal_move & door, (broozer,  True_(), (climb | propeller_o | (mini_o & (carry | (wall_jump & logic_hard))))& question_switch), (climb | propeller_o | (mini_o & (carry | (wall_jump & logic_hard))))),  #  7-GhostHousehosthouse
    "7-Tower"  : Level(pipe & button_down & button_up & normal_move & tower_rules & tiltlift, (True_(), True_(), True_()), True_()),  # -8 7-Tower
    "7-Castle"  : Level(pipe & button_down & button_up & normal_move & castle_rule & (run | (super_mario & logic_hard)), (super_mario, spin_jump | logic_hard, wall_jump | propeller_o)),  # 7-Castle
# world 8
    "8-1"  : Level(normal_move & jump & run & pipe & button_up & (button_left | logic_hard) & TimeRule(150), (True_(), carry_block & POW, buzzy_beatle & (((super_mario | lava_rock) & (spring | spin_jump)) | propeller_o))),  # -1
    "8-2"  : Level(normal_move & button_left & pipe & button_down & TimeRule(100), (True_(), True_(), True_()), button_left),  # -2
    "8-3"  : Level(pipe & button_down & button_up & normal_move & (run | crouch) & TimeRule(100), (True_(), True_(), True_())),  # -3
    "8-4"  : Level(pipe & button_down & button_up & normal_move & swim & question_switch & TimeRule(150), (True_(),True_(),True_())),  # -4
    "8-5"  : Level(pipe & button_down & button_up & normal_move, (True_(), carry, True_())),  # -5
    "8-6"  : Level(pipe & button_down & button_up & normal_move & climb & jump & button_up & pipe & (spring | propeller_o), (True_(), climb & (propeller | wall_jump), True_())),  # -6
    "8-7"  : Level(pipe & button_down & button_up & normal_move & spine_coaster& TimeRule(200), (True_(), True_(), True_())),  # -7
    "8-Tower"  : Level(pipe & button_down & button_up & normal_move&tower_rules & TimeRule(200), (True_(), True_(), True_())),  # -8 8-Tower
    "8-Castle"  : Level(normal_move & castle_rule & button_down & pipe & ((propeller & crouch) | logic_hard), (True_(), True_(), True_())),  # -9 8-Castle
    "8-Airship"  : Level(pipe & button_down & normal_move & ground_pound & spin_jump & super_mario & lift, (True_(), True_(), propeller | (ground_pound & ((mini_o & (wall_jump | run)) | (logic_hard & run & carry))))),  # -10 8-Airship
# world 9
    "9-1"  : Level(pipe & button_down & button_up & normal_move, (logic_normal | propeller | mini_o, True_(), True_())),  # -1
    "9-2"  : Level(normal_move & lift & (mini_o | (run & climb) | swim | (peng_o & crouch & run)) & (run | logic_hard), (True_(), swim, (carry & ((mini_o & ground_pound) | (run & climb) | swim)) | (peng_o & crouch & run))),  # -2
    "9-3"  : Level(pipe  & normal_move & (run | logic_normal), (p_switch & button_down & button_up, (run | (propeller_o & logic_hard)) & p_switch & button_up, logic_hard | run | propeller_o | mini_o)),  # -3
    "9-4"  : Level(pipe & button_down & button_up & normal_move & (run | propeller_o | mini_o | ice | peng_o), (wall_jump | propeller_o, carry | propeller_o, ice | peng_o)),  # -4
    "9-5"  : Level(pipe & button_down & button_up & normal_move & (question_switch | wall_jump | propeller_o | logic_hard), (True_(), True_(), (ice_o | peng | propeller_o))),  # -5
    "9-6"  : Level(pipe & button_down & button_up & normal_move & (run | propeller_o | mini_o), (True_(), logic_hard | propeller_o | ((run | mini_o) & wall_jump), True_())),  # -6
    "9-7"  : Level(pipe & button_down & button_up & normal_move & (run | ((mini_o | wall_jump | propeller_o) & logic_hard)), (True_(), True_(), ((run | logic_hard) & (wall_jump | propeller_o)))),  # -7
    "9-8"  : Level(pipe & button_down & button_up & normal_move & bounce_cloud, (carry | propeller | mini, True_(), True_())),  # -8
# world Coin
    "Coin-1" : Level(normal_move & pipe, (True_(),POW & (ground_pound | koopa | carry_block), (logic_hard | (carry_shell & koopa) | carry_block) & POW)),
    "Coin-2": Level(normal_move, (True_(), True_(), True_())),
    "Coin-3": Level(normal_move & door, (True_(), True_(), True_())),
    "Coin-4": Level(normal_move & lift, (True_(), True_(), True_())),
    "Coin-5": Level(normal_move & pipe, (super_mario & ground_pound, True_(), True_())),
# Cannons
    "1-Cannon" : Level(True_(), (True_(),True_(),True_())),
    "2-Cannon": Level(True_(), (True_(), True_(), True_())),
    "3-Cannon": Level(True_(), (True_(), True_(), True_())),
    "4-Cannon": Level(True_(), (True_(), True_(), True_())),
    "5-Cannon": Level(True_(), (True_(), True_(), True_())),
    "6-Cannon": Level(True_(), (True_(), True_(), True_())),

}

for level in LEVELS:
    assert name_base(*level) in LevelRules.keys(), f"missing level : {name_base(*level)}"

def get_level_connections() -> List[List[List[int]]]:
    connections = []
    connections += [
        [ # world 1
            [1],
            [2], #-1
            [3],#-2
            [7],#-3
            [5,6],#-4
            [8],#-5
            [8],#-6
            [4],# -Towerower
            [] # -Castleaslte
        ],
        [  # world 2
            [1,2],
            [3],  # -1
            [3],  # -2
            [7],  # -3
            [5,6,8],  # -4
            [],  # -5
            [],  # -6
            [4],  # -Towerower
            []  # -Castleaslte
        ],
        [  # world 3
            [1],
            [2],  # -1
            [3,6,7],  # -2
            [],  # -3
            [8],  # -4
            [],  # -5
            [],  # -6
            [4],  # -Towerower
            []  # -Castleaslte
        ],
        [  # world 4
            [1],
            [2,3],  # -1
            [7],  # -2
            [7],  # -3
            [6],  # -4
            [8],  # -5
            [5],  # -6
            [4],  # -Towerower
            [9],  # -Castleaslte
            [] #airship
        ],
        [  # world 5
            [1],
            [2,3],  # -1
            [7],  # -2
            [7],  # -3
            [5,6,8],  # -4
            [],  # -5
            [],  # -6
            [4],  # -Towerower
            []  # -Castleaslte
        ],
        [  # world 6
            [1],
            [2,3],  # -1
            [4],  # -2
            [7],  # -3
            [7],  # -4
            [6],  # -5
            [8],  # -6
            [5],  # -Tower
            [9],  # -Castleaslte
            [] # - airship
        ],
        [  # world 7
            [1],
            [2],  # -1
            [3],  # -2
            [8],  # -3
            [5],  # -4
            [9],  # -5
            [9],  # -6
            [4], # - 7 # GhostHouse
            [7],  # -Tower
            []  # -Castleaslte
        ],
        [  # world 8
            [1],
            [2],  # -1
            [3],  # -2
            [8],  # -3
            [5],  # -4
            [6],  # -5
            [10],  # -6
            [], # -7
            [4],  # -Towerower
            [],  # -Castleaslte
            [9] #- airship
        ],
        [  # world 9
            [1,2,3,4,5,6,7,8],
            [],  # -1
            [],  # -2
            [],  # -3
            [],  # -4
            [],  # -5
            [],  # -6
            [],  # -7
            []  # -8
        ],
        [ # world coin

        ],
        [ # cannon connections

        ],

    ]
    return connections

CannonConnections = [

]


LEVEL_SECOND_HALF_OF_WORLDS : List[List[int]] = [
    [4,5,6,8], # 1
    [4,5,6,8], # 2
    [4,5,8], # 3
    [4,5,6,8,9], # 4
    [4,5,6,8], # 5
    [5,6,8,9], # 6
    [4,5,6,7,9], # 7
    [7,4,5,6,9,10], # 8
    [5,6,7,8],  # 9
    [4,5], # Coin
]



class Block(NamedTuple):
    name  : str
    #have a field for rule / area ??
    pos_x : int
    pos_y : int
    pos_z : int = 0
    rule : Rule = True_()


    def __eq__(self, other) -> bool:
        if type(other) != type(self):
            raise NotImplemented
            #raise TypeError(f"Invalid type {type(other)} of {other}")

        return (self.pos_x, self.pos_y, self.pos_z) == (other.pos_x, other.pos_y, other.pos_z)

def get_block_id(world_num : int, level_num : int) -> List[Block]:
    block_ids : Dict[str, List[Block]] = defaultdict(list)
    block_ids.update({
        "1-1" : [
            Block("At Start 1", 0x446a0000, 0xc40c0000, 0xc2c80000),
            Block("At Start 2", 0x44850000, 0xc40c0000, 0xc2c80000),
            Block("At Start 3", 0x44850000, 0xc3f80000, 0xc2c80000),

            Block("Before pipes",  0x450a8000, 0xc3e80000, 0x43f20000),

            Block("Multicoin brick before checkpoint", 0x45298000, 0xc3f80000, 0xc2c80000),

            Block("Coinblock after checkpoint 1", 0x45568000, 0xc4020000, 0xc2c80000),
            Block("Propeller After checkpoint", 0x45588000, 0xc4020000, 0xc2c80000),
            Block("Coinblock after checkpoint 2", 0x45578000, 0xc4020000, 0xc2c80000),
            #Block("", 0x45588000, 0xc4000000, 0xc2c80000),
            #Block("", 0x45578000, 0xc4000000, 0xc2c80000),
            #Block("", 0x45568000, 0xc4000000, 0xc2c80000),

            Block("Propeller under orange walk", 0x458cc000, 0xc3f80000, 0xc2c80000),

            Block("Multicoin 1 under orange walk", 0x45920000, 0xc40c0000, 0xc2c80000),
            Block("Multicoin 2 under orange walk", 0x45990000, 0xc40c0000, 0xc2c80000),

            Block("1up above pipe", 0x45a90000, 0xc4000000, 0xc2c80000),

            Block("Secret 1up 1", 0x45580000, 0xc4000000, 0xc2c80000),
            Block("Secret 1up 2", 0x45b90000, 0xc4100000, 0xc2c80000), #why are they the same, do we need the extra precision?
            Block("Secret 1up 3", 0x45b90000, 0xc4100000, 0xc2c80000),

        ],

        "1-2" : [
            Block("", 0,0,0),
        ],

        "2-1": [
            Block("", 0, 0, 0),
        ],

        "3-1": [
            Block("", 0, 0, 0),
        ],

        "4-1": [
            Block("", 0, 0, 0),
        ],

        "5-1": [
            Block("", 0, 0, 0),
        ],

        "6-1": [
            Block("", 0, 0, 0),
        ],

        "7-1": [
            Block("", 0, 0, 0),
        ],

        "8-1": [
            Block("", 0, 0, 0),
        ],

        "9-1": [
            Block("", 0, 0, 0),
        ],

        "Coin-1": [
            Block("", 0, 0, 0),
        ],

        "1-Cannon": [
            Block("", 0, 0, 0),
        ],

    })

    return block_ids[name_base(world_num,level_num)]

#enterences

def GRP(*varg):
    return map(lambda  x :  0x00001000 | x | 0x00002000, varg)

#class ENT(NamedTuple):
#    world : int
#    level : int
#    area : int
#    enterence : int

def ENT(wld = 1, lvl = 2, area = 1, ent = 1):
    return ((wld - 1) << 24) + ((lvl - 1) << 16) + ((area - 1) << 8) + ((ent) << 0)

PIPE_LIST  = [
    ENT(1, 1, 1, 4), ENT(1, 1, 1, 5), ENT(1, 1, 1, 6), ENT(1, 1, 1, 7),
    ENT(1, 1, 1, 100), ENT(1, 1, 1, 101), ENT(1, 1, 1, 102), ENT(1, 1, 1, 103),
    ## Area 2
    *GRP(ENT(1, 1, 2, 3), ENT(1, 1, 2, 4)),
    *GRP(ENT(1, 1, 2, 5), ENT(1, 1, 2, 6)),

    # 01-02
    ## Area 1
    ENT(1, 2, 1, 1), *GRP(ENT(1, 2, 1, 5)),
    ## Area 2
    *GRP(ENT(1, 2, 2, 0), ENT(1, 2, 2, 1), ENT(1, 2, 2, 2), ENT(1, 2, 2, 3),
        ENT(1, 2, 2, 4), ENT(1, 2, 2, 8), ENT(1, 2, 2, 100), ENT(1, 2, 2, 101),
        ENT(1, 2, 2, 102), ENT(1, 2, 2, 103), ENT(1, 2, 2, 104),
        ENT(1, 2, 2, 105), ENT(1, 2, 2, 106), ENT(1, 2, 2, 107)),
    *GRP(ENT(1, 2, 2, 5), ENT(1, 2, 2, 6)),
    *GRP(ENT(1, 2, 2, 9), ENT(1, 2, 2, 10)),

    # 01-03
    ## Area 1
    ENT(1, 3, 1, 2), ENT(1, 3, 1, 3), ENT(1, 3, 1, 4), ENT(1, 3, 1, 6),
    ENT(1, 3, 1, 100), ENT(1, 3, 1, 101), ENT(1, 3, 1, 102), ENT(1, 3, 1, 103),
    ENT(1, 3, 1, 104), ENT(1, 3, 1, 105), ENT(1, 3, 1, 106), ENT(1, 3, 1, 107),
    ENT(1, 3, 1, 108),
    ## Area 2
    *GRP(ENT(1, 3, 2, 0), ENT(1, 3, 2, 1)),
    *GRP(ENT(1, 3, 2, 2), ENT(1, 3, 2, 3)),
    ## Area 3
    *GRP(ENT(1, 3, 3, 0)),

    # 01-04
    ## Area 1
    ENT(1, 4, 1, 1), *GRP(ENT(1, 4, 1, 2)),
    ## Area 2
    *GRP(ENT(1, 4, 2, 1), ENT(1, 4, 2, 2), ENT(1, 4, 2, 3), ENT(1, 4, 2, 6),
        ENT(1, 4, 2, 100), ENT(1, 4, 2, 101), ENT(1, 4, 2, 102),
        ENT(1, 4, 2, 103), ENT(1, 4, 2, 104), ENT(1, 4, 2, 105),
        ENT(1, 4, 2, 106), ENT(1, 4, 2, 107), ENT(1, 4, 2, 108),
        ENT(1, 4, 2, 109), ENT(1, 4, 2, 110), ENT(1, 4, 2, 111),
        ENT(1, 4, 2, 112), ENT(1, 4, 2, 113)),
    *GRP(ENT(1, 4, 2, 4), ENT(1, 4, 2, 5)),

    # Skip: 01-05

    # 01-06
    ## Area 1
    ENT(1, 6, 1, 1), ENT(1, 6, 1, 2), ENT(1, 6, 1, 7), ENT(1, 6, 1, 100),
    ENT(1, 6, 1, 101), ENT(1, 6, 1, 102),
    ## Area 2
    *GRP(ENT(1, 6, 2, 0), ENT(1, 6, 2, 1), ENT(1, 6, 2, 100), ENT(1, 6, 2, 101)),
    ## Area 3
    ENT(1, 6, 3, 2), # Enterable via vine from area 1

    # 01-20 (Coin Battle)
    ## Area 1
    *GRP(ENT(1, 20, 1, 1), ENT(1, 20, 1, 100), ENT(1, 20, 1, 101)),
    ## Area 2
    *GRP(ENT(1, 20, 2, 1)),
    ## Skip: Area 3

    # Skip: 01-22 (Tower)

    # 01-24 (Castle)
    ## Area 1
    ENT(1, 24, 1, 3),
    *GRP(ENT(1, 24, 1, 4)), # Exclusive because this pipe isn't accessible
    ENT(1, 24, 1, 7), ENT(1, 24, 1, 10), # Accessible via jumping
    ## Skip: Area 2
    ## Area 3
    *GRP(ENT(1, 24, 3, 1), ENT(1, 24, 3, 2)),

    # WORLD 2

    # 02-01
    ## Area 1
    ENT(2, 1, 1, 100),

    # 02-02
    ## Area 1
    # ENT(2, 2, 1, 6),
    ENT(2, 2, 1, 7), ENT(2, 2, 1, 11),
    ## Area 2
    *GRP(ENT(2, 2, 2, 1)), *GRP(ENT(2, 2, 2, 8), ENT(2, 2, 2, 9)),
    ## Area 3
    ENT(2, 2, 3, 1), ENT(2, 2, 3, 3), # Last two accessible via quicksand pit
    *GRP(ENT(2, 2, 3, 2)), *GRP(ENT(2, 2, 3, 11)),

    # 02-03
    ## Area 1
    ENT(2, 3, 1, 1), *GRP(ENT(2, 3, 1, 2), ENT(2, 3, 1, 4)),
    ## Area 2
    *GRP(ENT(2, 3, 2, 0)),
    ## Area 3
    *GRP(ENT(2, 3, 3, 0), ENT(2, 3, 3, 1)),
    ## Area 4
    *GRP(ENT(2, 3, 4, 0), ENT(2, 3, 4, 1), ENT(2, 3, 4, 2), ENT(2, 3, 4, 3),
        ENT(2, 3, 4, 5), ENT(2, 3, 4, 6), ENT(2, 3, 4, 100), ENT(2, 3, 4, 101),
        ENT(2, 3, 4, 102), ENT(2, 3, 4, 103), ENT(2, 3, 4, 104),
        ENT(2, 3, 4, 105), ENT(2, 3, 4, 106)),

    # 02-04
    ## Area 1
    ENT(2, 4, 1, 2), ENT(2, 4, 1, 3), ENT(2, 4, 1, 4), ENT(2, 4, 1, 5),
    ENT(2, 4, 1, 7), ENT(2, 4, 1, 12), ENT(2, 4, 1, 13), ENT(2, 4, 1, 100),
    ENT(2, 4, 1, 101), ENT(2, 4, 1, 102), ENT(2, 4, 1, 103), ENT(2, 4, 1, 104),
    *GRP(ENT(2, 4, 1, 8)), ENT(2, 4, 1, 10), # Accessible via vine
    *GRP(ENT(2, 4, 1, 11)),
    ## Area 2
    *GRP(ENT(2, 4, 2, 1), ENT(2, 4, 2, 2)),
    *GRP(ENT(2, 4, 2, 3), ENT(2, 4, 2, 4)),

    # 02-05
    ## Area 1
    ENT(2, 5, 1, 2),
    ## Area 2
    ENT(2, 5, 2, 1), # Accessible via secret entrance

    # 02-06
    ## Area 1
    ENT(2, 6, 1, 2), ENT(2, 6, 1, 5), ENT(2, 6, 1, 6), ENT(2, 6, 1, 7),
    ENT(2, 6, 1, 100), ENT(2, 6, 1, 101), ENT(2, 6, 1, 102),
    *GRP(ENT(2, 6, 1, 8)), *GRP(ENT(2, 6, 1, 9)),
    ## Area 2
    *GRP(ENT(2, 6, 2, 3), ENT(2, 6, 2, 4)),

    # 02-20 (Coin Battle)
    ## Area 1
    *GRP(ENT(2, 20, 1, 100), ENT(2, 20, 1, 101), ENT(2, 20, 1, 102),
        ENT(2, 20, 1, 103), ENT(2, 20, 1, 104), ENT(2, 20, 1, 105)),
    ## Skip: Area 2

    # Skip: 02-22 (Tower)

    # 02-24 (Castle)
    ## Area 1
    ENT(2, 24, 1, 100), ENT(2, 24, 1, 101), ENT(2, 24, 1, 102),
    ## Skip: Area 2

    # WORLD 3

    # 03-01
    ## Area 1
    ENT(3, 1, 1, 1), ENT(3, 1, 1, 100), ENT(3, 1, 1, 101), ENT(3, 1, 1, 102),
    ENT(3, 1, 1, 103), ENT(3, 1, 1, 104),
    ## Area 2
    *GRP(ENT(3, 1, 2, 0), ENT(3, 1, 2, 1), ENT(3, 1, 2, 100), ENT(3, 1, 2, 101)),
    ## Area 3
    *GRP(ENT(3, 1, 3, 0)),

    # 03-02
    ## Area 1
    ENT(3, 2, 1, 2), ENT(3, 2, 1, 3),
    ## Area 2
    *GRP(ENT(3, 2, 2, 1), ENT(3, 2, 2, 2)),

    # 03-03
    ## Area 1
    ENT(3, 3, 1, 1), ENT(3, 3, 1, 2),
    ## Area 2
    *GRP(ENT(3, 3, 2, 0), ENT(3, 3, 2, 1), ENT(3, 3, 2, 100)),
    ## Area 3
    *GRP(ENT(3, 3, 3, 0), ENT(3, 3, 3, 1), ENT(3, 3, 3, 3)),
    *GRP(ENT(3, 3, 3, 4)), *GRP(ENT(3, 3, 3, 2), ENT(3, 3, 3, 6)),

    # 03-04
    ## Area 1
    ENT(3, 4, 1, 2), ENT(3, 4, 1, 100),
    ## Area 2
    *GRP(ENT(3, 4, 2, 0), ENT(3, 4, 2, 1)),
    ## Area 3
    *GRP(ENT(3, 4, 3, 0)),

    # 03-05
    ## Area 1
    ENT(3, 5, 1, 1), *GRP(ENT(3, 5, 1, 3), ENT(3, 5, 1, 4)), ENT(3, 5, 1, 6),
    ## Area 2
    *GRP(ENT(3, 5, 2, 5)), *GRP(ENT(3, 5, 2, 7)),

    # Skip: 03-20 (Coin Battle)

    # 03-21 (Ghost House)
    ## Area 1
    ENT(3, 21, 1, 0), ENT(3, 21, 1, 7), ENT(3, 21, 1, 100), ENT(3, 21, 1, 101),
    *GRP(ENT(3, 21, 1, 4)), *GRP(ENT(3, 21, 1, 5)),
    *GRP(ENT(3, 21, 1, 6), ENT(3, 21, 1, 2)),
    ## Area 2
    *GRP(ENT(3, 21, 2, 0), ENT(3, 21, 2, 3), ENT(3, 21, 2, 4),
        ENT(3, 21, 2, 100)),
    ## Area 3
    *GRP(ENT(3, 21, 3, 0)), *GRP(ENT(3, 21, 3, 1)),
    ## Area 4
    *GRP(ENT(3, 21, 4, 1)), *GRP(ENT(3, 21, 4, 5)),

    # Skip: 03-22 (Tower)

    # 03-24 (Castle)
    ## Area 1
    ENT(3, 24, 1, 2), *GRP(ENT(3, 24, 1, 3)), ENT(3, 24, 1, 4), ENT(3, 24, 1, 7),
    *GRP(ENT(3, 24, 1, 8), ENT(3, 24, 1, 10)), ENT(3, 24, 1, 9),
    *GRP(ENT(3, 24, 1, 5), ENT(3, 24, 1, 100)),
    ## Skip: Area 2

    # WORLD 4

    # 04-01
    ## Area 1
    ENT(4, 1, 1, 1), *GRP(ENT(4, 1, 1, 2)), # This pipe is inaccessible
    ENT(4, 1, 1, 4), ENT(4, 1, 1, 5), ENT(4, 1, 1, 100), ENT(4, 1, 1, 101),
    ENT(4, 1, 1, 102), ENT(4, 1, 1, 103), ENT(4, 1, 1, 104), ENT(4, 1, 1, 105),
    ENT(4, 1, 1, 106), ENT(4, 1, 1, 107), ENT(4, 1, 1, 108), ENT(4, 1, 1, 109),
    ENT(4, 1, 1, 110),
    ## Area 2
    *GRP(ENT(4, 1, 2, 0), ENT(4, 1, 2, 1)),
    ## Area 3
    *GRP(ENT(4, 1, 3, 0), ENT(4, 1, 3, 1)),

    # Skip: 04-02

    # 04-03
    ## Area 1
    # ENT(4, 3, 1, 2),
    *GRP(ENT(4, 3, 1, 3), ENT(4, 3, 1, 4)), ENT(4, 3, 1, 5), ENT(4, 3, 1, 6),
    *GRP(ENT(4, 3, 1, 7)),

    # 04-04
    ## Area 1
    ENT(4, 4, 1, 1), *GRP(ENT(4, 4, 1, 2)),
    *GRP(ENT(4, 4, 1, 3), ENT(4, 4, 1, 4)),
    ## Area 2
    *GRP(ENT(4, 4, 2, 1), ENT(4, 4, 2, 2), ENT(4, 4, 2, 4), ENT(4, 4, 2, 5),
        ENT(4, 4, 2, 6), ENT(4, 4, 2, 9), ENT(4, 4, 2, 100), ENT(4, 4, 2, 101),
        ENT(4, 4, 2, 102), ENT(4, 4, 2, 103), ENT(4, 4, 2, 104),
        ENT(4, 4, 2, 105), ENT(4, 4, 2, 106), ENT(4, 4, 2, 107),
        ENT(4, 4, 2, 108), ENT(4, 4, 2, 109), ENT(4, 4, 2, 110),
        ENT(4, 4, 2, 113), ENT(4, 4, 2, 114), ENT(4, 4, 2, 115),
        ENT(4, 4, 2, 116), ENT(4, 4, 2, 117), ENT(4, 4, 2, 118),
        ENT(4, 4, 2, 119), ENT(4, 4, 2, 120), ENT(4, 4, 2, 121),
        ENT(4, 4, 2, 122)),

    *GRP(ENT(4, 4, 2, 7), ENT(4, 4, 2, 8)),

    # 04-05
    ## Area 1
    ENT(4, 5, 1, 2), *GRP(ENT(4, 5, 1, 3), ENT(4, 5, 1, 4)), ENT(4, 5, 1, 5),
    ENT(4, 5, 1, 100), ENT(4, 5, 1, 101), ENT(4, 5, 1, 102), ENT(4, 5, 1, 103),
    ENT(4, 5, 1, 104), ENT(4, 5, 1, 105), ENT(4, 5, 1, 106), ENT(4, 5, 1, 107),
    ENT(4, 5, 1, 108), ENT(4, 5, 1, 109), ENT(4, 5, 1, 110), ENT(4, 5, 1, 111),

    # Skip: 04-20 (Coin Battle)

    # 04-21 (Ghost House)
    ## Area 1
    ENT(4, 21, 1, 0), ENT(4, 21, 1, 1), ENT(4, 21, 1, 2),
    ## Area 2
    *GRP(ENT(4, 21, 2, 0), ENT(4, 21, 2, 2), ENT(4, 21, 2, 3)),
    ## Area 3
    *GRP(ENT(4, 21, 3, 0), ENT(4, 21, 3, 2), ENT(4, 21, 3, 100),
        ENT(4, 21, 3, 101), ENT(4, 21, 3, 102)),
    ## Area 4
    *GRP(ENT(4, 21, 4, 1)), *GRP(ENT(4, 21, 4, 2)), *GRP(ENT(4, 21, 4, 16)),

    # 04-22 (Tower)
    ## Area 1
    ENT(4, 22, 1, 1), *GRP(ENT(4, 22, 1, 2)),
    *GRP(ENT(4, 22, 1, 3)), # 2 is not reachable from 3
    *GRP(ENT(4, 22, 1, 4), ENT(4, 22, 1, 5)),
    *GRP(ENT(4, 22, 1, 6), ENT(4, 22, 1, 8)),
    ## Skip: Area 2
    ## Area 3
    *GRP(ENT(4, 22, 3, 1)),

    # 04-24 (Castle)
    ## Skip: Area 1
    ## Skip: Area 2
    ## Area 3
    ENT(4, 24, 3, 1), ENT(4, 24, 3, 7), # Last 2 reachable via door
    *GRP(ENT(4, 24, 3, 3), ENT(4, 24, 3, 4)),
    *GRP(ENT(4, 24, 3, 6), ENT(4, 24, 3, 8)),
    ## Area 4
    *GRP(ENT(4, 24, 4, 0)), *GRP(ENT(4, 24, 4, 2)),

    # 04-38 (Airship)
    ## Area 1
    ENT(4, 38, 1, 1), ENT(4, 38, 1, 3), *GRP(ENT(4, 38, 1, 4), ENT(4, 38, 1, 5)),
    ENT(4, 38, 1, 6), *GRP(ENT(4, 38, 1, 8)), ENT(4, 38, 1, 100),
    ENT(4, 38, 1, 101), ENT(4, 38, 1, 102),

    # WORLD 5

    # 05-01
    ## Area 1
    ENT(5, 1, 1, 3), ENT(5, 1, 1, 4), *GRP(ENT(5, 1, 1, 5)), # Not enterable
    ENT(5, 1, 1, 6), # Reachable from 5
    ## Area 2
    *GRP(ENT(5, 1, 2, 0), ENT(5, 1, 2, 1)),

    # 05-02
    ## Area 1
    ENT(5, 2, 1, 1), *GRP(ENT(5, 2, 1, 2)),
    ## Area 2
    *GRP(ENT(5, 2, 2, 1), ENT(5, 2, 2, 2), ENT(5, 2, 2, 9), ENT(5, 2, 2, 13),
        ENT(5, 2, 2, 17)),
    ENT(5, 2, 2, 8), ENT(5, 2, 2, 12),
    ENT(5, 2, 2, 16), # Last 3: Reachable via jumping entrance

    # 05-03
    ## Area 1
    ENT(5, 3, 1, 2), *GRP(ENT(5, 3, 1, 3)), ENT(5, 3, 1, 4), ENT(5, 3, 1, 6),
    ENT(5, 3, 1, 100),
    ## Area 2
    *GRP(ENT(5, 3, 2, 0)),
    ## Area 3
    *GRP(ENT(5, 3, 3, 0)),

    # 05-04
    ## Area 1
    ENT(5, 4, 1, 1), *GRP(ENT(5, 4, 1, 2)), ENT(5, 4, 1, 3),
    *GRP(ENT(5, 4, 1, 4)),

    # 05-05
    ## Area 1
    ENT(5, 5, 1, 2), *GRP(ENT(5, 5, 1, 3)),

    # 05-20 (Coin Battle)
    ## Area 1
    ENT(5, 20, 1, 1),
    ## Area 2
    *GRP(ENT(5, 20, 2, 2)),

    # 05-21 (Ghost House)
    ## Area 1
    ENT(5, 21, 1, 0), ENT(5, 21, 1, 1), ENT(5, 21, 1, 2), ENT(5, 21, 1, 3),
    ENT(5, 21, 1, 4), ENT(5, 21, 1, 5), ENT(5, 21, 1, 100), ENT(5, 21, 1, 101),
    *GRP(ENT(5, 21, 1, 16), ENT(5, 21, 1, 17)),
    *GRP(ENT(5, 21, 1, 32), ENT(5, 21, 1, 33)),
    ## Area 2
    *GRP(ENT(5, 21, 2, 0), ENT(5, 21, 2, 1)),
    ## Area 3
    *GRP(ENT(5, 21, 3, 0), ENT(5, 21, 3, 3), ENT(5, 21, 3, 100),
        ENT(5, 21, 3, 101), ENT(5, 21, 3, 102)),
    *GRP(ENT(5, 21, 3, 7), ENT(5, 21, 3, 8)),
    ## Area 4
    *GRP(ENT(5, 21, 4, 0)), *GRP(ENT(5, 21, 4, 16)),

    # Skip: 05-22 (Tower)

    # Skip: 05-24 (Castle)

    # WORLD 6

    # 06-01
    ## Area 1
    ENT(6, 1, 1, 2),
    *GRP(ENT(6, 1, 1, 5)), # I'd say 5 is not reachable, at least not feasibly
    ## Area 2
    *GRP(ENT(6, 1, 2, 3), ENT(6, 1, 2, 4)),

    # 06-02
    ## Area 1
    ENT(6, 2, 1, 1),
    ## Area 2
    *GRP(ENT(6, 2, 2, 1)),
    ## Area 3
    *GRP(ENT(6, 2, 3, 0), ENT(6, 2, 3, 1)),
    ## Area 4
    *GRP(ENT(6, 2, 4, 0), ENT(6, 2, 4, 2), ENT(6, 2, 4, 3), ENT(6, 2, 4, 6),
        ENT(6, 2, 4, 100)),

    # 06-03
    ## Area 1
    ENT(6, 3, 1, 1), ENT(6, 3, 1, 100),

    *GRP(ENT(6, 3, 1, 4), ENT(6, 3, 1, 102)), ENT(6, 3, 1, 3),
    ENT(6, 3, 1, 101), # Last 2: Reachable from 4 and 102

    *GRP(ENT(6, 3, 1, 2), ENT(6, 3, 1, 103), ENT(6, 3, 1, 104),
        ENT(6, 3, 1, 105), ENT(6, 3, 1, 106), ENT(6, 3, 1, 107),
        ENT(6, 3, 1, 108)),

    ## Area 2
    # These are non-pipe entrances but they count anyway
    *GRP(ENT(6, 3, 2, 1), ENT(6, 3, 2, 3), ENT(6, 3, 2, 4), ENT(6, 3, 2, 5)),

    # 06-04
    ## Area 1
    ENT(6, 4, 1, 2), ENT(6, 4, 1, 3), ENT(6, 4, 1, 4), *GRP(ENT(6, 4, 1, 5)),
    ## Area 2
    *GRP(ENT(6, 4, 2, 1), ENT(6, 4, 2, 2)),

    # 06-05
    ## Area 1
    ENT(6, 5, 1, 1),
    ## Area 2
    *GRP(ENT(6, 5, 2, 0)),

    # 06-06
    ## Area 1
    *GRP(ENT(6, 6, 1, 2)), *GRP(ENT(6, 6, 1, 3)),
    ## Area 2
    *GRP(ENT(6, 6, 2, 2), ENT(6, 6, 2, 4)),
    *GRP(ENT(6, 6, 2, 5), ENT(6, 6, 2, 6)),

    # 06-22 (Tower)
    ## Area 1
    ENT(6, 22, 1, 2), ENT(6, 22, 1, 4),
    ## Skip: Area 2
    ## Area 3
    *GRP(ENT(6, 22, 3, 1), ENT(6, 22, 3, 2)),

    # 06-24 (Castle)
    ## Area 1
    ENT(6, 24, 1, 1), *GRP(ENT(6, 24, 1, 2)),
    ## Skip: Area 2

    # 06-38 (Airship)
    ## Area 1
    ENT(6, 38, 1, 1), *GRP(ENT(6, 38, 1, 2)), ENT(6, 38, 1, 3),
    *GRP(ENT(6, 38, 1, 4)), # Autoscroll is limiting here
    ENT(6, 38, 1, 5), ENT(6, 38, 1, 6),

    # WORLD 7

    # 07-01
    ## Area 1
    ENT(7, 1, 1, 1), ENT(7, 1, 1, 2),
    ## Area 2
    *GRP(ENT(7, 1, 2, 1), ENT(7, 1, 2, 2), ENT(7, 1, 2, 3), ENT(7, 1, 2, 4),
        ENT(7, 1, 2, 100), ENT(7, 1, 2, 101), ENT(7, 1, 2, 102),
        ENT(7, 1, 2, 103), ENT(7, 1, 2, 104), ENT(7, 1, 2, 105),
        ENT(7, 1, 2, 106), ENT(7, 1, 2, 107), ENT(7, 1, 2, 108),
        ENT(7, 1, 2, 109), ENT(7, 1, 2, 110), ENT(7, 1, 2, 111),
        ENT(7, 1, 2, 112), ENT(7, 1, 2, 113), ENT(7, 1, 2, 114),
        ENT(7, 1, 2, 115), ENT(7, 1, 2, 116), ENT(7, 1, 2, 117),
        ENT(7, 1, 2, 118), ENT(7, 1, 2, 119), ENT(7, 1, 2, 120),
        ENT(7, 1, 2, 121)),

    *GRP(ENT(7, 1, 2, 5), ENT(7, 1, 2, 6)),

    # 07-02
    ## Area 1
    ENT(7, 2, 1, 1), ENT(7, 2, 1, 2), *GRP(ENT(7, 2, 1, 3), ENT(7, 2, 1, 4)),

    # Skip: 07-03

    # 07-04
    ## Area 1
    ENT(7, 4, 1, 100), ENT(7, 4, 1, 101), ENT(7, 4, 1, 1),

    *GRP(ENT(7, 4, 1, 2), ENT(7, 4, 1, 3), ENT(7, 4, 1, 102), ENT(7, 4, 1, 103),
        ENT(7, 4, 1, 104), ENT(7, 4, 1, 105), ENT(7, 4, 1, 106),
        ENT(7, 4, 1, 107)),

    *GRP(ENT(7, 4, 1, 4), ENT(7, 4, 1, 5), ENT(7, 4, 1, 108), ENT(7, 4, 1, 109),
        ENT(7, 4, 1, 110), ENT(7, 4, 1, 111)),

    *GRP(ENT(7, 4, 1, 6), ENT(7, 4, 1, 7), ENT(7, 4, 1, 9), ENT(7, 4, 1, 112),
        ENT(7, 4, 1, 113), ENT(7, 4, 1, 114), ENT(7, 4, 1, 115)),

    *GRP(ENT(7, 4, 1, 10), ENT(7, 4, 1, 11)),

    *GRP(ENT(7, 4, 1, 8)),

    # 07-05
    ## Area 1
    ENT(7, 5, 1, 100),

    # 07-06
    ## Area 1
    ENT(7, 6, 1, 1), ENT(7, 6, 1, 2), *GRP(ENT(7, 6, 1, 3), ENT(7, 6, 1, 4)),

    # 07-21 (Ghost House)
    ## Area 1
    ENT(7, 21, 1, 0), ENT(7, 21, 1, 1), ENT(7, 21, 1, 2), ENT(7, 21, 1, 100),
    ## Area 2
    *GRP(ENT(7, 21, 2, 0), ENT(7, 21, 2, 1)),
    ## Area 3
    # 0 is unreachable from the other entrances in the area
    *GRP(ENT(7, 21, 3, 0)),
    *GRP(ENT(7, 21, 3, 6), ENT(7, 21, 3, 100), ENT(7, 21, 3, 101),
        ENT(7, 21, 3, 102), ENT(7, 21, 3, 103)),
    *GRP(ENT(7, 21, 3, 1), ENT(7, 21, 3, 3)),
    *GRP(ENT(7, 21, 3, 2), ENT(7, 21, 3, 104)),
    ## Area 4
    *GRP(ENT(7, 21, 4, 0)), *GRP(ENT(7, 21, 4, 16)), *GRP(ENT(7, 21, 4, 18)),

    # 07-22 (Tower)
    ## Area 1
    ENT(7, 22, 1, 1), *GRP(ENT(7, 22, 1, 5)),
    ## Skip: Area 2
    ## Area 3
    ENT(7, 22, 3, 2),
    ENT(7, 22, 3, 7), # Strange situation: 7 here will always have an entrance
    # from the beginning of the level

    # 07-24 (Castle)
    ## Area 1
    ENT(7, 24, 1, 3), ENT(7, 24, 1, 5), ENT(7, 24, 1, 6), ENT(7, 24, 1, 8),

    *GRP(ENT(7, 24, 1, 7), ENT(7, 24, 1, 9)),
    ## Skip: Area 2

    # WORLD 8

    # 08-01
    ## Area 1
    ENT(8, 1, 1, 1), ENT(8, 1, 1, 3), *GRP(ENT(8, 1, 1, 2), ENT(8, 1, 1, 4)),

    # 08-02
    ## Area 1
    ENT(8, 2, 1, 1),
    *GRP(ENT(8, 2, 1, 2), ENT(8, 2, 1, 3), ENT(8, 2, 1, 6), ENT(8, 2, 1, 100)),
    *GRP(ENT(8, 2, 1, 4)), *GRP(ENT(8, 2, 1, 7)),

    ## Area 2
    *GRP(ENT(8, 2, 2, 3), ENT(8, 2, 2, 4), ENT(8, 2, 2, 5), ENT(8, 2, 2, 100)),

    # 08-03
    ## Area 1
    ENT(8, 3, 1, 4), *GRP(ENT(8, 3, 1, 5)),

    # 08-04
    ## Area 1
    ENT(8, 4, 1, 1),
    ## Area 2
    *GRP(ENT(8, 4, 2, 0), ENT(8, 4, 2, 1), ENT(8, 4, 2, 7)),
    *GRP(ENT(8, 4, 2, 2), ENT(8, 4, 2, 3)),
    *GRP(ENT(8, 4, 2, 4), ENT(8, 4, 2, 6), ENT(8, 4, 2, 100), ENT(8, 4, 2, 101),
        ENT(8, 4, 2, 102), ENT(8, 4, 2, 103)),
    *GRP(ENT(8, 4, 2, 9)),

    ## Area 3
    *GRP(ENT(8, 4, 3, 0)),

    # 08-05
    ## Area 1
    ENT(8, 5, 1, 2), *GRP(ENT(8, 5, 1, 3)),

    # 08-06
    ## Area 1
    ENT(8, 6, 1, 2), *GRP(ENT(8, 6, 1, 3)), *GRP(ENT(8, 6, 1, 4)),
    *GRP(ENT(8, 6, 1, 5)),

    # 08-07
    ## Area 1
    ENT(8, 7, 1, 1),
    ## Area 2
    *GRP(ENT(8, 7, 2, 1)),

    # Skip: 08-22 (Tower)

    # 08-24 (Castle)
    ## Area 1
    ENT(8, 24, 1, 1),
    ## Area 2
    *GRP(ENT(8, 24, 2, 2)),
    ## Area 3
    *GRP(ENT(8, 24, 3, 4)),
    ## Skip: Area 4

    # 08-38 (Airship)
    ## Area 1
    *GRP(ENT(8, 38, 1, 2)), ENT(8, 38, 1, 3),
    # Next two are in the same area, but 4 is unreachable from 5
    *GRP(ENT(8, 38, 1, 4)), *GRP(ENT(8, 38, 1, 5)),
    # Same with these two
    *GRP(ENT(8, 38, 1, 6)), *GRP(ENT(8, 38, 1, 1)),

    # WORLD 9

    # 09-01
    ## Area 1
    ENT(9, 1, 1, 1), ENT(9, 1, 1, 4), ENT(9, 1, 1, 100), ENT(9, 1, 1, 101),
    ENT(9, 1, 1, 102), ENT(9, 1, 1, 103),
    ## Area 2
    *GRP(ENT(9, 1, 2, 0), ENT(9, 1, 2, 1)),

    # 09-02
    ## Area 1
    ENT(9, 2, 1, 2), ENT(9, 2, 1, 5), ENT(9, 2, 1, 100), ENT(9, 2, 1, 101),
    ENT(9, 2, 1, 102), ENT(9, 2, 1, 103), ENT(9, 2, 1, 104),
    ## Area 2
    *GRP(ENT(9, 2, 2, 3), ENT(9, 2, 2, 4), ENT(9, 2, 2, 100), ENT(9, 2, 2, 101),
        ENT(9, 2, 2, 102), ENT(9, 2, 2, 103), ENT(9, 2, 2, 104)),

    # 09-03
    ## Area 1
    ENT(9, 3, 1, 1), ENT(9, 3, 1, 2), ENT(9, 3, 1, 4), ENT(9, 3, 1, 5),
    *GRP(ENT(9, 3, 1, 7), ENT(9, 3, 1, 8)), *GRP(ENT(9, 3, 1, 11)),
    ## Area 2
    *GRP(ENT(9, 3, 2, 2)),

    # 09-04
    ## Area 1
    ENT(9, 4, 1, 2), ENT(9, 4, 1, 4), ENT(9, 4, 1, 100), ENT(9, 4, 1, 101),
    ENT(9, 4, 1, 102), ENT(9, 4, 1, 103), ENT(9, 4, 1, 104), ENT(9, 4, 1, 105),
    ENT(9, 4, 1, 106), ENT(9, 4, 1, 107), ENT(9, 4, 1, 108), ENT(9, 4, 1, 109),
    ENT(9, 4, 1, 110), ENT(9, 4, 1, 111), ENT(9, 4, 1, 112), ENT(9, 4, 1, 113),
    ENT(9, 4, 1, 114), ENT(9, 4, 1, 115), ENT(9, 4, 1, 116), ENT(9, 4, 1, 117),

    *GRP(ENT(9, 4, 1, 3)), # Not accessible from these other pipes
    *GRP(ENT(9, 4, 1, 5), ENT(9, 4, 1, 118), ENT(9, 4, 1, 119),
        ENT(9, 4, 1, 120), ENT(9, 4, 1, 121), ENT(9, 4, 1, 122)),

    # 09-05
    ## Area 1
    ENT(9, 5, 1, 2), *GRP(ENT(9, 5, 1, 3)),

    # 09-06
    ## Area 1
    ENT(9, 6, 1, 2), *GRP(ENT(9, 6, 1, 3)),

    # 09-07
    ## Area 1
    ENT(9, 7, 1, 100), ENT(9, 7, 1, 101), ENT(9, 7, 1, 102), ENT(9, 7, 1, 103),
    ENT(9, 7, 1, 104), ENT(9, 7, 1, 105), ENT(9, 7, 1, 106), ENT(9, 7, 1, 107),
    ENT(9, 7, 1, 108), ENT(9, 7, 1, 109), ENT(9, 7, 1, 110), ENT(9, 7, 1, 111),
    ENT(9, 7, 1, 112), ENT(9, 7, 1, 113), ENT(9, 7, 1, 114), ENT(9, 7, 1, 115),
    ENT(9, 7, 1, 116), ENT(9, 7, 1, 117), ENT(9, 7, 1, 118), ENT(9, 7, 1, 119),
    ENT(9, 7, 1, 120), ENT(9, 7, 1, 121),

    # This entrance will be skipped if the entry count is an odd number
    *GRP(ENT(2, 20, 2, 1)),
]

# ger rules
all_ger_levels = {}

class Connection(NamedTuple):
    to : int
    rule : Rule = True_()
    returnable : bool = False
    id : int = -1

class Area(NamedTuple):
    number : int
    con : List[Connection] = []

class GerLevel(NamedTuple):
    starcoins : List[int]
    starcoins: List[int]
    areas: List[Area]
    exit: int
    secret_exit: int = -1
    red_coin_ring : int = 5



def add_level(name : str, starcoins : List[int], areas: list, exit : int, secret_exit : int = -1, red_coin_ring  :int =5 ):
    all_ger_levels.update({name : GerLevel(starcoins, areas, exit, secret_exit=secret_exit, red_coin_ring=red_coin_ring)})

add_level("1-1", starcoins = [1,3,5], exit=4, secret_exit=5, red_coin_ring=5, areas = [
  Area(1, con=[
      Connection(2, True_(), id=-1),
      Connection(3, door, returnable=True, id=76), # the first underground section
      Connection(4),
  ]),
  Area(2),# after the first walljump
])

add_level("1-2", [1,2,3], exit=3, areas= [
    Area(1, con=[])
])

