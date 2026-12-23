import io
from enum import IntEnum
from typing import List, Dict
import zipfile
from pathlib import Path

import Utils
from . import PowerPCInstructions
from .PowerPCInstructions import *
from .lib.wii_code_tools.lib_wii_code_tools import address_maps as lib_address_maps
from ..Common import *
from ..Utils import int_to_bytes


class CodePatch:
    addr: int
    code: bytes
    origin : bytes | None
    name : str | None
    clear : bool

    def __init__(self, addr: int, code: bytes, origin : bytes | None = None , name : str | None = None, clear=True) -> None:
        #assert len(code) == 4, f"code needs to have length 4, has length {len(code)}"
        #if not origin is None:
        #    assert len(origin) == 4, f"origin needs to have length 4, has length {len(origin)}"
        self.addr = addr
        self.code = code
        self.origin = origin
        self.name = name
        self.clear = clear

class SymbolReader(object):
    def __init__(self, _file):
        #self.symbol_db = pandas.read_table(_file,sep=r"\s+", names=["symbol", "address", "type"], dtype = {"symbol" : str, "address" : str, "type" : str})
        self.db_address = []
        self.db_symbols = []
        for line in _file.readlines():

            split_line = line.split(" ")
            while len(split_line) > 3:
                split_line.pop(split_line.index(''))
            symbol, address, _type = split_line
            self.db_symbols.append(symbol)
            self.db_address.append(int(address,16))


    def get_address_from_symbol(self, symbol_name : str) -> int:
        index = self.db_symbols.index(symbol_name)
        address = self.db_address[index]
        return address

#class SPRITEID(object):
#    def __init__(self, this_version):
#        self.Koopa = 57
#        self.GOOMBA = 20
#        self.SPRING = 536


class PROFILEID(object):
    def __init__(self, this_version):
        self.PSwitch    = 73
        self.HNSwitch   = 72
        self.QSwitch    = 74
        self.Coin       = 401
        self.YoshiEgg   = 330
        self.VolcanoRock    = 345
        self.SandPillar     = 320
        self.FireLamp       = 558
        self.underwater_lamp = 618
        self.roating_lamp    = 552#419

        self.POW        = 417
        self.GlowBLock  = 412
        self.Barrel         = 418
        self.SPRING     = 497
        self.PropellerBlock = 413
        self.GrabbableIce   = 416


        self.BouncyCloud    = 466
        self.titltlift_Remocon = 460
        self.tiltlift_Balance = 464
        self.tiltlift_xline   = 465
        self.SnakeBlock     = 500
        self.BoneRide       = 589
        self.MovingPinkMushroom = 477
        self.NiceBoat       = 476
        self.enemy_raft      = 588
        self.lift_rail = 457
        self.lift_norail = 140
        self.lift_scale = 506
        self.lift_start_player = 473
        self.lift_fall = 459
        self.lift_screw = 474
        self.lift_arrow_up_down = 587
        self.lift_left_right = 432
        self.lift_large = 484
        self.lift_controllable = 590
        #self.ice_floe = 456 crash the game in 3-4



        self.FireBro                        = 110
        self.BoomorangBro                   = 111
        self.HammerBro                      = 112
        self.IceBro                         = 113
        self.Koopa                          =  54
        self.KoopaParatroopa                =  55
        self.DryBone                        = 163
        self.GOOMBA                         = 51
        self.Spike                          = 373
        self.meach_koopa                    = 135
        self.Spiny                          = 57
        self.Spiny_upside_down              = 58
        self.Wiggler                        = 174
        self.BulletBill_launcher            = 470
        self.BulletBill_launcher_rotating   = 494
        self.BulletBill_spawn_area          = 316
        self.BulletBill_launcher_rising     = 556
        self.BramBall                       = 323
        self.PiranaPlant_up                 =  91
        self.PiranaPlant_down               =  92
        self.PiranaPlant_right              =  93
        self.PiranaPlant_left               =  94
        self.PiranaPlant_fire_up            =  95
        self.PiranaPlant_fire_down          =  96
        self.PiranaPlant_fire_right         =  97
        self.PiranaPlant_fire_left          =  98
        self.PiranaPlant_grounded           =  99
        self.PiranaPlant_walking            = 103
        self.PiranaPlant_water              = 332
        self.PiranaPlant_grounded_fire      = 101
        self.CheepCheep_small               = 159
        self.CheepCheep_large               = 161
        self.CheepCheep_blue                = 160
        self.Urchin                         = 284
        self.LavaBubble                     =  80
        self.Pokey                          = 145
        self.BuzzyBeatle                    =  56
        self.Boo                            = 176
        self.Penguin                        = 198
        self.Goombrat                       = 292
        self.foo                            = 326
        self.Broozer                        = 139
        self.Fuzzy                          = 144
        self.SpikeTop                       =  87
        self.FireSnake                      = 194
        self.Swoop                          = 131
        self.monty_mole                     = 348
        self.rocky_wrench                   = 349
        self.bom_omb                        = 133
        self.blooper                        = 149
        self.blooper_family                 = 150
        self.crowber                        = 178


class MemoryAddresses(object):
    #spriteID : SPRITEID
    profileID : PROFILEID

    def __init__(self, this_version):
        if is_nsmbwapworld_frozen():
            with zipfile.ZipFile(Path(__file__).parent.parent.parent) as zf:
                #memorymap_path = zipfile.Path(zf) / "NSMBW_client" / "wii_code_tools" /"address-map.txt"
                memory_path = r"nsmbw/NSMBW_client/lib/wii_code_tools/address-map.txt"
                with io.TextIOWrapper(zf.open(memory_path), encoding="utf-8") as f:
                    self.mappers = lib_address_maps.load_address_map(f)
                symbol_path = r"nsmbw/NSMBW_client/lib/wii_code_tools/SYMBOL_MAP_P1_SHORTENED.map"
                with io.TextIOWrapper(zf.open(symbol_path), encoding="utf-8") as f:
                    self.symbol_reader = SymbolReader(f)
        else:
            memorymap_path = Path(__file__).parent.parent / "NSMBW_client" / "lib" / "wii_code_tools" / "address-map.txt"
            with Path(memorymap_path).open('r', encoding='utf-8') as f:
                self.mappers = lib_address_maps.load_address_map(f)
            symbol_path = Path(__file__).parent.parent / "NSMBW_client" / "lib" / "wii_code_tools"  / "SYMBOL_MAP_P1_SHORTENED.map"
            with Path(symbol_path).open('r', encoding='utf-8') as f:
                    self.symbol_reader = SymbolReader(f)
        self.this_version = this_version
        #self.spriteID = SPRITEID(self.this_version)
        self.profileID = PROFILEID(self.this_version)


        self.SC_current_level = self.map_between("E2",0x803741B0)

        self.level_world = self.map_between("E2",0x80315B9F)
        #self.level_stat = self.map_between("E2",0x80C8084F)
        #self.inventory_items = self.map_between("E2",0x80C807E9)

        self.world_level = self.map_between("E2",0x80315B9C)
        self.level_level = self.map_between("E2",0x80315B9D)
        self.hm_stats = self.hard_code({"E2" : 0x80C80EDC})
        self.sc_currentlevel = self.map_between("E2",0x803741B0)

        #self.world_stats = self.map_between("E2",0x80C80812) # dSaveMng_c::getSaveGame

        #self.save_file_2_pointer = self.map_between("E2", 0x80c807e0)

        #self.world_stats_pointer_pointer = self.map_between("E2",0x80C7F494) # holds pointer to 8042F680 in memeory US rev2
        self.dSaveMng_c_pointer = self.map_between("P1", 0x8042a320) #dSaveMng_c::m_instance


        self.map_world = self.map_between("E2",0x8042A04B)
        self.game_recording_state = self.map_between("E2",0x80315b98)

        #81549FCF
        play_bas_add = 0x8154459F
        self.powerup_state = list([ play_bas_add + i* 0x2D18 for i in range(4)]) # might be offsey with 0x2d08+0x1
        assert len(self.powerup_state) == PLAYER_COUNT, f"Powerup_state address list is of wrong size {len(self.powerup_state)}"

        # memory map doesnt work for this for some reason
        #self.powerup_state = 0x8154CCE7

        self.mario_lifecount = [self.map_between("E2",0x80354E90+i*4) for i in range(PLAYER_COUNT)] # JUST GEUSSING DATA STRUCTURE
        assert len(self.mario_lifecount) == PLAYER_COUNT, f"Mario life count address list is of wrong size {len(self.mario_lifecount)}"

        self.on_map = self.map_between("E2",0x80424798)
        #self.player1_pointer = self.map_between("E2",0x8015e4278)

        self.red_switch_state = self.map_between("E2",0x80d253d4)
        self.time_left = self.map_between("E2",0x80d25bf8)


        #self.savefile1_1_1 = self.hard_code({"E2" : 0x80c7fed3})
        self.savefile_num = self.map_between("E2",0x80c7f7c6)
        self.savefile2_offset = 0x860# = Save File 2 Offset
        self.savefile3_offset = 0x1300# = Save File 3 Offset

        self.address_swing_up = self.map_between("E2",0x80136710)
        self.address_swing_down = self.map_between("E2",0x801367E0)
        self.address_hang_ground = self.map_between("E2",0x80135810)
        self.address_hang_water = self.map_from_symbol("_ZN7dAcPy_c19checkCliffHangWaterEv")

        self.address_vine = self.map_between("E2", 0x8154C818) # 43=hang vine, 45= normal
        #self.address_p_switch = self.map_between("E2", 0x815E4338)
        self.address_star = self.map_between("E2", 0x8154C874)
        #self.address_question_switch = self.map_between("E2", 0x8042A078) #pointer, other guess 0x8042A1D8

        self.address_kani_walk = self.map_between("P1", 0x80135670)
        self.address_kani_hang = self.map_between("P1", 0x80135b00)
        #self.address_pipe = self.map_between()

        #80057650 removes both walk and run speed
        # 8042bb20 # speed mult value
        #self.address_big_jump = self.map_between("P1", 0x8005e758)


        self.death_address = self.map_between("E2",0x800555DC)
        self.in_stage_flag = self.hard_code({ "E2" : 0x80c72260})

        #0x154ba0c  [32-bit BE] [NTSC,PAL] Character Pointer Slot 1 (Not necessarily Player 1)



        # water movement speed
        #self.water_movement_speed  =self.map_between("P1", 0x80935b18)
        self.water_speed_if_in = self.hard_code({ "E2" : 0x8154C8DA}) #self.map_between("P1", 0x8154C8DA)

        self.coins = self.map_between("E2", 0x80354EA3)

        self.main_menu_adress = self.map_between("E2", 0x81028e82)

        self.red_coin_timer_pointer     = self.map_between("E2", 0x8042a078)
        self.red_coin_amount_pointer    = self.map_between("E2", 0x80429f10)

        self.current_position_on_map = self.hard_code({"E2" :  0x815e48a8})
        #self.map_between("E2", 0x815e48a8)
        #0x15 = Fortress 0x17 = Castle 0x19 = Green Toad House 0x1a, 1c = Red Toad House 0x1b = Yellow Toad House 0x23 = Cannon 0x26 = Arrow Spot 0x28 = Peach's Castle 0xfffffffe = Moving on slope 0xffffffff = "Free Movement" Path


        # retro archivments
        # Who can move the moving platform in 7-4 [8-Bit]  0x15e456a or 0x15e4569

        # 0x154ba0c player 1 pointer, : look into

        # [640 bytes] Overworld enemy info 0xd25100

        # [32-bit BE] [PAL] Red coins Pointer 0x42a1f0
        # +0x114=[32-bit BE] Current Red Coins. Goes up to 0x7 then back to 0x0 when collecting the 8th one, so you need to also check that the timer at 0x42a078 did not run out
        # +0x118=[32-bit BE] Current Red Coins for some stages. 1-5 (second set) 4-1, 4-3, 4-5, 5-3, 5-Castle

        custom_base = 0x80BBB000
        self.custom_clear_cache     = custom_base  + 4 * 0
        self.custom_roulette        = custom_base  + 4 * 1
        self.custom_coinblock_x     = custom_base  + 4 * 2
        self.custom_coinblock_y     = custom_base  + 4 * 3
        self.custom_coinblock_z     = custom_base  + 4 * 4
        self.custom_brickblock_x    = custom_base  + 4 * 5
        self.custom_brickblock_y    = custom_base  + 4 * 6
        self.custom_use_riivolution = custom_base  + 4 * 7
        self.custom_enterence_pointer = custom_base  + 4 * 8
        self.custom_enterence_processes = custom_base  + 4 * 9
        self.custom_peach_castle_starcoin = custom_base  + 4 * 10
        self.custom_world_second_half_unlock = custom_base  + 4 * 11
        self.custom_level_unlock_type           = custom_base + 4 * 12
        self.custom_bowser_unlocked             = custom_base + 4 * 13
        self.custom_world9_locked_byte          = custom_base + 4 * 14




        # movement etc patches
        self.patch_check_point = self.create_patch("P1",0x807E215C, instru_6000, origin=instru_beq + val_0014, name="check point")
        self.patch_spin_jump = self.create_patch("P1", 0x8005e780, instru_lbz_r3 + val_0000, origin=instru_lbz_r3 + val_0017, name="spin_jump")

        self.patch_climb_pole = [self.create_patch("E2", 0x80072180, PowerPCInstructions.instru_li_r3 + PowerPCInstructions.reg_r0, origin =b'\x94\x21\xff\xb0', name="climb_pole1"),
                                 self.create_patch("E2", 0x80072184, PowerPCInstructions.instru_blr, origin=b'\x7c\x08\x02\xa6', name ="climb_pole2")]
        self.patch_climb_ladder = self.create_patch(f"E2", 0x800d1dc0, PowerPCInstructions.instru_blr, b"\x2c\x05" + PowerPCInstructions.reg_r0, name="climb_ladder")
        self.patch_climb_tarzan_vine = self.create_patch("P1", 0x80137460, PowerPCInstructions.instru_blr, PowerPCInstructions.instru_stwu + b"\xff\xc0", "climb_tarzan")
        self.patch_climb_vine_still = self.create_patch("E2", 0x80132c70, PowerPCInstructions.instru_blr, PowerPCInstructions.instru_stwu + b"\xff\xc0", "vine_still")
        self.patch_climb_vine_fall = self.create_patch("E2", 0x801327f0, PowerPCInstructions.instru_blr, PowerPCInstructions.instru_stwu + b"\xff\xc0", "vine_fall")

        button_off_instru = PowerPCInstructions.instru_lhz + b'\x03\x00\x00'
        button_on_instru = PowerPCInstructions.instru_lhz + b'\x03\x00\x04'


        self.patch_throw = self.create_patch("P1", 0x8005e680, PowerPCInstructions.instru_blr, b'\x4b\xff\xff\x50', "throw")
        self.patch_carry_shell = [self.create_patch("P1", 0x8005e5f0, b'\x38\x00\x00\x00', button_on_instru,"carry_shell1"),
                                  self.create_patch("P1", 0x8005e5fc, b'\x38\x00\x00\x00', button_on_instru,"carry_shell2")]
        self.patch_carry_block = self.create_patch("P1", 0x8012e330, PowerPCInstructions.instru_blr, b'\x94\x21\xff\xf0')


        self.patch_button_run = self.create_patch("P1",0x8005e610,PowerPCInstructions.instru_lhz + b'\x03\xff\xff', button_on_instru,"button_run")
        self.patch_button_right = self.create_patch("P1", 0x8005e520, button_off_instru,button_on_instru,"button_right")
        self.patch_button_left = self.create_patch("P1", 0x8005e510,button_off_instru,button_on_instru, "button_left")
        self.patch_button_up = self.create_patch("P1", 0x8005e4f0, button_off_instru,button_on_instru,"button_up")
        self.patch_button_down = self.create_patch("P1", 0x8005e500,button_off_instru,button_on_instru, "button_down")

        self.patch_button_reverse = [self.create_patch("P1", 0x8005e524, b'\x54\x03\x07\x38', b'\x54\x03\x07\x7a', "button_right_reverse"),
                                     self.create_patch("P1", 0x8005e514, b'\x54\x03\x07\x7a', b'\x54\x03\x07\x38', "button_left_reverse")]


        self.patch_goomba_speed = [self.create_patch("E2", 0x80ad2870, int_to_bytes(0x40000000, 4),int_to_bytes(0x3f000000, 4), "goomba_speed1" ), # f2.0 # f-2.0
                                   self.create_patch("E2", 0x80ad2874, int_to_bytes(0xc0000000, 4),int_to_bytes(0xbf000000, 4), "goomba_speed1" )]# f2.0 # f-2.0

        self.patch_player_super_speed = [self.create_patch("P1", 0x80376ca0, b'\x40\xa0\x00\x00', b'\x3f\xc0\x00\x00', "player_speed_walk", clear=False),
                                         self.create_patch("P1", 0x80376ca8, b'\x41\x20\x00\x00', b'\x40\x40\x00\x00',"player_speed_run", clear=False),
                                         self.create_patch("P1", 0x80376cac, b'\x41\x20\x00\x00', b'\x3d\xcc\xcc\xcd', "player_speed_accel_right", clear=False)]

        self.patch_player_slow_speed = [self.create_patch("P1", 0x80376ca0, b'\x3f\x40\x00\x00', b'\x3f\xc0\x00\x00', "player_speed_walk", clear=False),
                                         self.create_patch("P1", 0x80376ca8, b'\x40\x00\x00\x00', b'\x40\x40\x00\x00',"player_speed_run", clear=False),
                                         self.create_patch("P1", 0x80376cac, b'\x3d\x4c\xcc\xcd', b'\x3d\xcc\xcc\xcd', "player_speed_accel_right", clear=False)]

        self.bosshealth1 = self.map_between("P1", 0x800987c0) # num = 6 * amount hits
        self.bosshealth2 = self.map_between("P1", 0x80b1fb40)
        self.bosshealthBowJR = self.map_between("P1", 0x8009b820)

        self.gravity_start = self.map_between("P1", 0x802f5938)

        # these patch values need to be diffrent for P1 at least, differ from decomp
        self.patch_p_switch = [
            #self.create_patch("P1", 0x809c6154, instru_noop, instru_bne + val_0010, "patch_p_switch_block"),
           #self.create_patch("P1", 0x80a197f8, 0x38000003, 0x38000001, "patch_p_switch"),
            #self.create_patch("P1", 0x8030a9a8, b'\x01\x91', b'\x00\x49', "patch_p_switch"),
            #self.create_patch("P1", 0x8031abf0, self.map_between("P1", 0x80428978), self.map_between("P1", 0x80428580), "patch_p_switch"),
            #self.create_patch("P1", 0x80000000, instru_blr,0x38000001, "patch_p_switch"),
            #self.create_patch("P1", 0x80036e20, instru_blr,0x9421fff0, "patch_p_switch"),
            #self.create_patch("P1", 0x800d87a8, 0x4800009c, 0x4182009c, "patch_p_switch"),
            #self.create_patch("P1", 0x800d8818, instru_noop, 0x4082001c, "patch_p_switch"),

            self.create_patch("P1", 0x800d87a0, instru_li_r0 + val_0000, 0x48000101, "patch_p_switch_timer"),
            self.create_patch("P1", 0x800d88f0, instru_blr, 0x38000001, "patch_p_switch_activation"),


        ]
        #self.patch_p_switch[0].addr = 0x80a19838

        # differences betwen P1 and E2 + ?swich seems to be default makes this patch hard to do
        self.patch_q_switch = [
            #self.create_patch("P1", 0x809c6168, instru_b+ b'\x00'+ val_0000, instru_bne + val_000c, "patch_q_switch_block"),
           #self.create_patch("P1", 0x80a197e4, 0x38800004, 0x38800000, "patch_q_switch"),
            #self.create_patch("P1", 0x8030a9d0, b'\x01\x91', b'\x00\x4a', "patch_q_switch")
            #self.create_patch("P1", 0x80000000, instru_blr, 0x38000002, "patch_q_switch")
            #CodePatch(, 0x28000049, 0x2800004a,"patch_q_switch")
            #does not work, just p-switch
            #self.create_patch("P1", 0x800d88f0, instru_blr, instru_li_r0 + val_0001, "patch_both_switches"),
            #self.create_patch("P1", 0x800d891c, 0x7ca00078, instru_li_r0 + val_0001, "?-switch = p_switch?"),

        ]
        #self.patch_q_switch[0].addr = 0x80a19898


        self.patch_goomba = self.create_patch("P1", 0x80031210, instru_blr, instru_stwu + val_fff0, "patch_goomba")

        self.sprite_init_table_start = self.map_between("P1", 0x8030a340)
        self.profile_init_table_start = self.map_between("P1", 0x8076a748)

        # what is origin ?????
        self.fast_countdown_speed = self.create_patch("P1", 0x800e3ab8, int_to_bytes(0x3403fe90, 4),int_to_bytes(0x42b80000, 4), name = "fast_countdown_speed" )

        self.patch_door = self.create_patch("E2",0x8002b2a4, PowerPCInstructions.instru_check_eq + PowerPCInstructions.val_ffff, PowerPCInstructions.instru_check_eq + PowerPCInstructions.val_0000)

        self.patch_pipe = self.create_patch("P1", 0x8004f300, PowerPCInstructions.instru_blr, PowerPCInstructions.instru_stwu + PowerPCInstructions.val_ffc0)

        self.patch_jump = self.create_patch("P1", 0x8005e758, PowerPCInstructions.instru_bne, PowerPCInstructions.instru_beq)

        self.patch_ground_pound = [self.create_patch("E2",0x8005E300, b'\x38\x60\x00\x00', b'\x94\x21\xFF\xF0'),
                                   self.create_patch("E2", 0x8005E304, PowerPCInstructions.instru_blr, b'\x7C\x08\x02\xA6'), ]

        self.patch_wall_slide = [
            self.create_patch("E2", 0x801284C0, b'\x38\x60\x00\x00', b'\x94\x21\xFF\xF0', ),
            self.create_patch("E2", 0x801284C4, PowerPCInstructions.instru_blr, b'\x7C\x08\x02\xA6', )

        ]

        self.patch_wall_jump = [
            self.create_patch("E2", 0x801285D0, b'\x38\x60\x00\x00', b'\x94\x21\xFF\xE0'),
            self.create_patch("E2", 0x801285D4, PowerPCInstructions.instru_blr, b'\x7C\x08\x02\xA6'),
        ]

        self.patch_crouch = [
            self.create_patch("E2", 0x8014DBB0,  b'\x38\x60\x00\x00' + PowerPCInstructions.instru_blr, b'\x94\x21\xFF\xF0' + b'\x7C\x08\x02\xA6', "yoshi"),
            self.create_patch("E2",0x8012D490, b'\x38\x60\x00\x00' + b'\x4E\x80\x00\x20', b'\x94\x21\xFF\xF0' + b'\x7C\x08\x02\xA6' ,"normal")
        ]

        self.patch_yoshi = [
            self.create_patch("P1", 0x802ef1f0, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00', b'\x3f\xc0\x00\x00\x40\x10\x00\x00\x40\x40\x00\x00', "no star"),
            self.create_patch("P1", 0x802ef268, b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00', b'\x3f\xc0\x00\x00\x40\x10\x00\x00\x40\x40\x00\x00', "with star")
        ]


        self.patch_star = [
            #self.create_patch("P1", 0x80A28430, 0x38A00000, 0x38A00294, name="patch_star")
            self.create_patch("P1", 0x80a28424, instru_noop, instru_beq + val_001c, name="patch_star_level")
        ]

        self.patch_stomp = [ # fumi = stomp
            #self.create_patch("P1", 0x80141830, instru_stwu + val_ffe0, name="patch_stomp"),
            #self.create_patch("P1", 0x800964a0, instru_stwu + val_ffd0, name="patch_stomp"),
            #self.create_patch("P1", 0x80141a34, instru_li_r3 + val_0001)
            #self.create_patch("P1", 0x80096500, instru_noop),
            #self.create_patch("P1", 0x80096508, instru_noop),
            #self.create_patch("P1", 0x800a2abc, instru_noop),
            #self.create_patch("P1", 0x80095d14, instru_noop),
            #self.create_patch("P1", 0x80095f24, instru_li_r3 + val_0001), # makes mario invincible
            #self.create_patch("P1", 0x80095a3c, instru_b + val_00 + val_001c),
            #self.create_patch("P1", 0x80056c08, instru_li_r3 + val_0001), # mini mario style jump
            #self.create_patch("P1", 0x80097244, instru_li_r3 + val_0000),
            #self.create_patch("P1", 0x80096fa4, instru_li_r3 + val_0000), # items and enemies are froozen and in quicksand
            #self.create_patch("P1", 0x80031aec, instru_noop),
            #self.create_patch("P1", 0x80097f20, ),
            #self.create_patch("P1", 0x80095c48, instru_noop),
            #self.create_patch("P1", 0x800317c8, instru_noop),
            #self.create_patch("P1", 0x800317d0, instru_noop),
            #self.create_patch("P1", 0x80057b40, instru_li_r3 + val_0001),
            #self.create_patch("P1", 0x801462a, instru_li_r3 + val_0001),

            #self.create_patch("P1", 0x801466b4, instru_li_r3 + val_0001),
            #self.create_patch("P1", 0x801466b8, instru_blr),
            #self.create_patch("P1", 0x8014629c, instru_noop),
            #self.create_patch("P1", 0x801462a0, instru_li_r3 + val_0001),
            #self.create_patch("P1", 0x8014627c, instru_li_r3 + val_0001),
            #self.create_patch("P1", 0x80057b40, instru_li_r3 + val_0001),

            #self.create_patch("P1", 0x80126650, instru_li_r3 + val_0000),
            #self.create_patch("P1", 0x80126654, instru_blr),
            #self.create_patch("P1", 0x80126650, instru_li_r3 + val_0000),
            #self.create_patch("P1", 0x80031ab4, instru_blr),
            #self.create_patch("P1", 0x80095520, instru_blr),
            #self.create_patch("P1", 0x800a1470, instru_blr),
            #self.create_patch("P1", 0x800a0ea0, instru_blr), # kinda works, doesnt kill but mario is also safe (invinvible enemy trap?)
            #self.create_patch("P1", 0x800a29c0, instru_li_r0 + val_0001),
            #self.create_patch("P1", 0x800a29c4, instru_blr),
            self.create_patch("P1", 0x800964a0, instru_li_r3 + val_0000, instru_stwu + val_ffd0, name="stomp"), #works!!!!!!!!!!
            self.create_patch("P1", 0x800964a4, instru_blr, b'\x7c\x07\x02\xa6', name="stomp"),
        ]

        #

        self.patch_triple_jump = [
            #self.create_patch("P1", 0x80127580, instru_noop, b'\x2c\x00' + val_0002, name="patch_triple"), #cmpwi
            #self.create_patch("P1", 0x80127584, instru_noop, b'\x40\x81' + val_000c, name="patch_triple"), # ble
            self.create_patch("P1", 0x80127570, instru_b +val_00 + val_0020, instru_bne + val_0020, name="patch_triple"),

        ]

        self.patch_net_punch = [
            self.create_patch("P1", 0x801337c4, instru_b + val_00 + b'\x00\x44', instru_beq + b'\x00\x44', name="patch_netpunch")
        ]


        self.adress_starting_world = self.map_between("P1", 0x80102bb8)

        self.patch_fast_timer = self.create_patch("P1",0x800e3ab8, 0x3403fe90,0x3403ffa4, name="fast_timer")

        self.address_starting_time = self.map_between("P1", 0x800e3a00)

        self.not_in_coin_battle = self.map_between("E2", 0x80429f30)

        ## patch patches ---------------------------------------------------

        #Skip title screen movies
        # credit to mkwcat for creating this patch
        patch_skipp_title_screen = [
            self.create_patch("P1",  0x80781FB8, int_to_bytes(0x60000000, 4), origin = instru_beq + val_0010),
            self.create_patch("P1", 0x80781FBC, int_to_bytes(0x38600000, 4), origin =instru_li_r3 + val_0001)
        ]

        # skip cutscene played when new file created
        # inspired by NSMBWerPlus https://github.com/Ryguy0777/NSMBWerPlus/blob/master/Kamek/bugfixes.yaml (doesnt work)
        # this (functioning) is my (miirouns) creation, you are allowed to use it without credit
        patch_skipp_intro_cutscene = [
            #self.create_patch("P1", 0x809191C8, instru_noop, origin=instru_li_r3 + val_0008),
            #self.create_patch("P1", 0x809191D8, instru_noop, origin= instru_b)
            self.create_patch("P1", 0x809191c4, instru_b+b'\x00\x00\x18', origin=instru_beq + val_0018, name="skipp_intro")

        ]

        #these 3 are from mkwcat pipe rando, line 580->587 https://github.com/mkwcat/nsmbw-pipe-randomizer/blob/master/src/nsmbw-random-pipe.cpp
        patch_show_all_world_sc_screen = [
            self.create_patch("P1", 0x807749A8, instru_li_r3 + val_0001, name="world"),
            self.create_patch("P1", 0x80776B00, instru_li_r3 + val_0001, name="airship"),
            self.create_patch("P1", 0x80776B3C, instru_li_r3 + val_0001, name="final_castle")
        ]

        #// Always go to the next world when the castle level is completed, reversed from mkwcat pipe rando
        patch_skipp_move_next_world = [
            #self.create_patch("P1", 0x808CC968, 0x41820050, name="skipp_move_next_world"), # beq instru
            #self.create_patch("P1", 0x808CC970, 0x41820048, name="skipp_move_next_world"), # beq instru
            self.create_patch("P1", 0x808cc9e0, instru_li_r3 + val_0000, name="skipp_move_next_world"),
            #self.create_patch("P1", 0x808cc9ec, instru_noop, name="skipp_move_next_world"),
        ]


        #Always can save patches, from mkwcat pipe rando
        patch_allways_save = [
            self.create_patch("P1", 0x8077AA7C, int_to_bytes(0x60000000, 4), name="patch_allways_save_message"),
            self.create_patch("P1", 0x8092FD00, int_to_bytes(0x38000002, 4), name="patch_allways_save_button_behavior")
        ]

        # Exit Course Anytime [mkwcat] https://github.com/mkwcat/gecko-codes/blob/master/source/nsmbw/Exit-Course-Anytime.cpp
        exit_course_anytime = self.create_patch("P1", 0x800B4EA8, instru_li_r3 + b'\x03' + b'\x01', name="exit_course_anytime")

        #disable_game_over_item_clear = self.create_patch("P1",0x80789038, instru_noop , name="DisableGameOverItemClear") # not working, by Li
        # fixed game_over_patch by miiroun (not completly fixed, still crash)
        #game_over_patch = [
        #    self.create_patch("P1",0x80789038, instru_noop , name="DisableGameOverItemClear"),
        #    self.create_patch("P1", 0x80789044, instru_noop, name="DisableGameOverItemClear"),
        #    self.create_patch("P1", 0x80789028, instru_noop, name="level_clear"),
        #]

        # Skip Wii Remote Strap Screen PAL by CLF78
        patch_skipp_wii_remote_strap_screen = [
            self.create_patch("P1", 0x803286CC, int_to_bytes(0x8015D010, 4), name = "patch_skipp_wii_remote_strap_screen" ),
            self.create_patch("P1", 0x803286C0, int_to_bytes(0x8015D0A0, 4), name = "patch_skipp_wii_remote_strap_screen"),
            self.create_patch("P1", 0x803286D8, int_to_bytes(0x8015CFC0, 4), name = "patch_skipp_wii_remote_strap_screen"),
        ]

        #lives_limit_change = [
        #    self.create_patch("P1", 0x80427C00, int_to_bytes(0x00002710, 4), name = "lives_limit_change" ),
        #    self.create_patch("P1", 0x80159A50, int_to_bytes(0x3882ab38, 4), name = "lives_limit_change"),
        #]

        exception_handler = self.create_patch("P1", 0x802D7528, int_to_bytes( 0x48000060, 4), name = "exception_handler")

        # these are created by MandyIGuess https://github.com/MandyIGuess/MandyIGuess/blob/master/NSMBW-Code-Hooks.md
        #fs_RemoveMultiSelect = [
        #    self.create_patch("P1", 0x80783D04, 0x4800001C, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x807837FC, instru_noop, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x8078380C, instru_noop, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x8078394C, instru_noop, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x8078395C, instru_noop, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x80784220, instru_noop, name="fs_RemoveMultiSelect"),
        #    self.create_patch("P1", 0x80784230, instru_noop, name="fs_RemoveMultiSelect"),
        #]

        #dontToggleSuperGuideBit = self.create_patch("P1", 0x8006066C, instru_noop, name="dontToggleSuperGuideBit")

        #dontLoseLives = self.create_patch("P1", 0x8006066C, instru_noop, name="dontLoseLives")

        worldMapAfterFinalBoss = [
            self.create_patch("P1", 0x807CF404, 0x38600003, name="worldMapAfterFinalBoss"),
            self.create_patch("P1", 0x807CF408, 0x38800000, name="worldMapAfterFinalBoss"),
        ]
        # end of MandyIGuess's patches

        disable_world9_sc_req = [
            self.create_patch("P1", 0x808ced20, instru_noop),
            self.create_patch("P1", 0x808ced2c, instru_noop),
            self.create_patch("P1", 0x808ca084, instru_noop),
            self.create_patch("P1", 0x800fd080, instru_noop),
            self.create_patch("P1", 0x80907da4, instru_li_r3 + val_0000),

            #self.create_patch("P1", 0x800fc534, 0x281e0000 )
        ]

        patch_hint_movie_viewing = [
            #self.create_patch("P1", 0x80916e04, instru_noop + instru_noop),
            #self.create_patch("P1", 0x80916e18, instru_noop + instru_noop),
            #self.create_patch("P1", 0x80916e24, instru_noop),

            #self.create_patch("P1", 0x801645d4, instru_noop),

            #self.create_patch("P1", 0x80916d50, instru_blr),

            #self.create_patch("P1", 0x80916c40, instru_blr),

            #self.create_patch("P1", 0x80916b70, instru_noop),

            #self.create_patch("P1", 0x80916ad0, instru_noop),

            #self.create_patch("P1", 0x809169b0, 0x4800),

            #self.create_patch("P1", 0x80916330, 0x4800),

            #self.create_patch("P1", 0x809163d0, instru_noop),

            #self.create_patch("P1", 0x809164ec, instru_noop),

            #self.create_patch("P1", 0x809165b0, instru_blr),

            #self.create_patch("P1", 0x809165e4, instru_noop),
        ]

        # this put all patches in a list that is called on connect
        self.patches : List[List[CodePatch] | CodePatch] = [
            #patch_skipp_title_screen,
            patch_skipp_intro_cutscene,
            patch_show_all_world_sc_screen,
            patch_skipp_move_next_world,
            patch_allways_save,
            exit_course_anytime,
            # disable_game_over_item_clear,
            #patch_skipp_wii_remote_strap_screen,
            exception_handler,
            #lives_limit_change,
            worldMapAfterFinalBoss,
            #dontToggleSuperGuideBit,
            #fs_RemoveMultiSelect,
            #disable_world9_sc_req,
            #game_over_patch,
            patch_hint_movie_viewing,
        ]

        # address 0x80162fb8 might be good to create a branch from


    def map_between(self, ver_from : str, address : int) -> int:
        mapper_from = self.mappers[ver_from]
        mapper_to = self.mappers[self.this_version]
        new_address = lib_address_maps.map_addr_from_to(mapper_from, mapper_to, address-1)+1
        if new_address is None:
            raise ValueError("Address not found")
        ported_address = self.acount_added_code(new_address)
        return ported_address

    def map_from_symbol(self, symbol_name : str) -> int:
        address = self.symbol_reader.get_address_from_symbol(symbol_name)
        ver_from = "P1"
        return self.map_between(ver_from, address)


    def hard_code(self, mem_addresses : Dict[str, int], default : str = "E2" ) -> int:
        val : int
        if self.this_version in mem_addresses.keys():
            val = mem_addresses[self.this_version]
        else:
            val = mem_addresses[default]

        val = self.acount_added_code(val)

        return val


    def acount_added_code(self, address: int) -> int:
        new_address = address
        if new_address >= 0x00000000:
            new_address += 0  # want to acount for size of loader etc
        assert 0x80000000 <= new_address <= 0x82000000, f"address {new_address : x} is out of range"
        return new_address


    def create_patch(self,ver_from : str,  addr: int, code: bytes | int, origin : bytes | int | None = None, name : str = "", clear = True) -> CodePatch:
        #assert len(code) == 4, f"Code {code} with name {name} should be 4 bytes"
        #if origin is not None:
            #assert len(origin) == 4, f"Origin {origin} should be 4 bytes"
        if type(code) is int:
            code = int_to_bytes(code, 4)
        if type(origin) is int:
            origin = int_to_bytes(origin, 4)

        return CodePatch(self.map_between(ver_from, addr), code, origin, name, clear)

