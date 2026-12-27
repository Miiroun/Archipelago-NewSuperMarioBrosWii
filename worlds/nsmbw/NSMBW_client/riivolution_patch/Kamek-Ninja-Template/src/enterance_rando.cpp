// based mostly on mkwcat's pipe randomizer
//https://github.com/mkwcat/nsmbw-pipe-randomizer/blob/master/src/nsmbw-random-pipe.cpp


#include "SndSceneMgr.hpp"
#include "d_actor.hpp"
#include "d_cs_seq_mgr.hpp"
#include "d_fader.hpp"
#include "d_game_com.hpp"
#include "d_info.hpp"
#include "d_next.hpp"
#include "d_pl_base.hpp"
#include "d_save_mng.hpp"
#include "d_sc_crsin.hpp"
#include "d_sc_stage.hpp"
#include "d_sc_wmap.hpp"
#include "d_scene.hpp"
#include "d_stage.hpp"
#include "lyt_base.hpp"
#include "m_fader.hpp"

#include "pipe_entry_list.h"
#include "types.h"

#include <kamek.h>
//#include <kameksdk.h>





enum RandBase {
    RAND_BASE_NEVER = 4, // rando turned off
    RAND_BASE_CLIENT = 5, // rando based on info from the archipelago client
};

extern RandBase g_randBase;
u16 g_entryLookup[PipeEntryCount] = { 0 };
bool g_madeEntryTable = false;




u32 g_playerStarTimer[4] = {0, 0, 0, 0};

void GoToNewStage(u32 index, dNext_c* next)
{
    dActor_c::mExecStopReq |= 0xF;

    // The fog is coming
    if (dScStage_c::m_gameMode == 4) {
        dFader_c::setFader(dFader_c::unk_fade_1);
    } else {
        dFader_c::setFader(next->fadeType);
    }

    dScCrsin_c::m_isDispOff = true;
    dScStage_c::m_exitMode = 4;

    // Save player star timer
    for (u32 i = 0; i < 4; i++) {
        g_playerStarTimer[i] = 0;

        daPlBase_c* ply = daPyMng_c::getPlayer(i);
        if (ply) {
            g_playerStarTimer[i] = ply->starTimer;
        }
    }

    u32 entry = 0;

    switch (g_randBase) {
    default: // Boot / Course
        // Not actually done on boot but it's indistinguishable
        /*
        if (!g_madeEntryTable) {
            MakeEntryTable(
                dGameCom::getRandom(0x10000) |
                (dGameCom::getRandom(0x10000) << 16)
            );
            g_madeEntryTable = true;
        }
        entry = g_entryLookup[index];
        */
        entry = index;
        break;


    case RAND_BASE_NEVER:
        if (index % 2 == 0) {
            entry = index+1;
        } else {
            entry = index-1;
        }
        break;
    case RAND_BASE_CLIENT:
        if (!g_madeEntryTable) {
            //MakeEntryTable(0);

            register u16* addr = &g_entryLookup[0];

            asm volatile {
                // load address into r12
                lis r12, 0x80BB
                ori r12, r12, 0xB000
                mr r10, addr
                stw r10, 0x20(r12)
            }

            for (int i = 0; i < PipeEntryCount; i++) {
                g_entryLookup[i] = i;
            }


            g_madeEntryTable = true;
        }

        volatile int var = *(volatile u8*)0x80BBB024u;
        //int var = 2;
        if (var != 0) {
            entry = g_entryLookup[index];
        } else {
            /*
            if (index % 2 == 0) {
                entry = index+1;
            } else {
                entry = index-1;
            }
            */
            entry = index;
        }
        break;
    }

    u32 entData = PipeEntryList[entry];

    dInfo_c::StartGameInfo_s sginfo;
    sginfo.unk_0 = 0;
    sginfo.replayType = 0;
    sginfo.entrance = entData & 0xFF;
    sginfo.area = (entData >> 8) & 0x0F;
    sginfo.unk_7 = 0;
    sginfo.purpose = 0;
    sginfo.world1 = (entData >> 24) & 0xFF;
    sginfo.level1 = (entData >> 16) & 0xFF;
    sginfo.world2 = (entData >> 24) & 0xFF;
    sginfo.level2 = (entData >> 16) & 0xFF;

    dInfo_c::instance()->startGame(sginfo);
}

kmBranchDefCpp(0x800D03B8, 0, void, dNext_c* next)
{
    // TODO: binary search maybe?
    u32 world = dInfo_c::m_startGameInfo.world1;
    u32 stage = dInfo_c::m_startGameInfo.level1;
    u32 area = (dScene_c::mPara >> 8) & 0xFF;
    u32 entrance = next->entrance.entryId;

    u32 entData = (world << 24) | (stage << 16) | (area << 8) | entrance;
    for (u32 i = 0; i < PipeEntryCount; i++) {
        if ((PipeEntryList[i] & 0xFFFF0FFF) == entData) {
            // This is one of our entrances!
            if (g_randBase != RAND_BASE_NEVER) {
                GoToNewStage(i, next);
                return;
            }
        }
    }

    next->changeScene();
}

/*
// Powerup persistance patches
kmCallDefCpp(0x80144D0C, u32, void)
{
    if (dScStage_c::m_exitMode == 4) {
        return 0;
    }

    return dScStage_c::m_exitMode;
}

kmBranchDefAsm(0x809251D8, 0)
{
    extern void RestorePlayerInfo();

    // clang-format off
    cmpwi r0, 4
    beqlr
    b RestorePlayerInfo
    // clang-format on
}
*/

// Worldmap node select patches

bool g_exitedLevel = false;

bool IsW3Scene2Stage(int level)
{
    switch (level + 1) {
    case 4:
    case 5:
    case 24: // Castle
    case 28: // Star Toad House
    case 29: // Powerup Toad House 2
        return true;
    }

    return false;
}

/*
kmCallDefCpp(0x80102580, void, int world, int r4, int r5)
{
    extern void GoToWorldMap(int, int, int);

    dScStage_c* stage = dScStage_c::instance();

    if (dScStage_c::m_exitMode == 0) {
        // Course Clear
        stage->enteredWorld = dInfo_c::m_startGameInfo.world2;
        stage->enteredLevel = dInfo_c::m_startGameInfo.level2;
        dScWMap_c::m_PrevWorldNo = stage->enteredWorld;
        dScWMap_c::m_PrevSceneNo = 0;

        // Second part of World 3
        if (stage->enteredWorld == 2 && IsW3Scene2Stage(stage->enteredLevel)) {
            dScWMap_c::m_PrevSceneNo = 1;
        }
    }

    g_exitedLevel = true;
    GoToWorldMap(dScWMap_c::m_PrevWorldNo, dScWMap_c::m_PrevSceneNo, r5);
}
*/

bool SkipNodeOverride(int world, int level)
{
    // In particular, ambush stages should be skipped
    if (level == 32 || level == 33 || level == 34) {
        return true;
    }

    return false;
}

kmCallDefCpp(0x808DF33C, void, u32 wm)
{
    extern void WM_PathInit(u32 wm); // 0x808E13F0
    extern u32 WM_GetNodeIDFromName(
        u32, const char* name,
        int r5
    ); // 0x800F3380
    extern bool WM_GetNodeNameFromStage(
        int world, int level,
        char* out
    ); // 0x800F9480


    if (g_exitedLevel &&
        !SkipNodeOverride(
            dInfo_c::m_startGameInfo.world2, dInfo_c::m_startGameInfo.level2
        )) {
        dScStage_c* stage = dScStage_c::instance();

        g_exitedLevel = false;
        if (stage->enteredWorld == 0xFF || stage->enteredLevel == 0xFF) {
            // This will happen when transferring to a different world
            stage->enteredWorld = dInfo_c::m_startGameInfo.world2;
            stage->enteredLevel = dInfo_c::m_startGameInfo.level2;

            dScWMap_c::m_WorldNo = stage->enteredWorld;
        }

        char name[8];
        WM_GetNodeNameFromStage(stage->enteredWorld, stage->enteredLevel, name);

        // Override the node chosen on entering the stage
        stage->wmNode = WM_GetNodeIDFromName(
            wm + *(int*) (wm + 0x338C) * 0x3F08 + 0x5C7F4, name, 13
        );
    }

    WM_PathInit(wm);
}

/*
kmCallDefCpp(0x808FB584, void, dMj2dGame_c* save)
{
    // Unlock all worlds from the start
    save->onWorldDataFlag(0, 1);
    save->onWorldDataFlag(1, 1);
    save->onWorldDataFlag(2, 1);
    save->onWorldDataFlag(3, 1);
    save->onWorldDataFlag(4, 1);
    save->onWorldDataFlag(5, 1);
    save->onWorldDataFlag(6, 1);
    save->onWorldDataFlag(7, 1);
    save->onWorldDataFlag(8, 1);
}
*/

// Show all worlds on Star Coin screen
//kmWrite32(0x807749A8, 0x38600001);

// Always show airship on Star Coin screen
//kmWrite32(0x80776B00, 0x38600001);

// Always show final castle in World 8 on Star Coin screen
//kmWrite32(0x80776B3C, 0x38600001);

// If the course is clear then it must be open

/*
extern "C" {
extern bool IsCourseClear__6dWmLibFii(int world, int stage);
}

// clang-format off
kmBranchDefAsm(0x800FA4A4, 0x800FA4A8)
{
    ble-    L_End

    mr      r3, r28
    mr      r4, r20
    bl      IsCourseClear__6dWmLibFii
    cmpwi   r3, 0
    beq-    L_NotClear

    // Branch will not be taken
    cmpw    r0, r0
    b       L_End

L_NotClear:
    // Branch will be taken
    li      r0, 1
    cmpwi   r0, 0

L_End:
    li      r26, 0
    blr
}
*/

/*
// clang-format on

extern bool IsWorldCollectionCoinComplete(int world);

// isSpecialWorldCourseOpen__6dWmLibFi
kmBranchDefCpp(0x800FC580, 0, bool, int stage)
{
    if (IsCourseClear__6dWmLibFii(8, stage)) {
        return true;
    }

    if (IsWorldCollectionCoinComplete(stage)) {
        return true;
    }

    return false;
}
*/

/*
// Always go to the next world when the castle level is completed
kmWrite32(0x808CC968, 0x41820050);
kmWrite32(0x808CC970, 0x41820048);
kmWrite32(0x808CC9E0, 0x38600001);

// Kick the player out of Peach's Castle

static u32 smc_demo_castle_in_fail[][2] = {
    {128, 0}, // lock_hud_visibility
    {114, 0}, // ?
    {136, 0}, // ?
    {0, 10}, // wait 10 frames
    {51, 0}, // set direction to up
    {19, 0}, // open castle doors
    {10, 0}, // trigger walking into castle animation
    {52, 0}, // set direction to down
    {0, 30}, // wait 30 frames
    {11, 1}, // trigger castle fail animation
    {20, 0}, // close castle doors
    {130, 0}, // ?
    {115, 0}, // ?
    {129, 0}, // unlock_hud_visibility
    {5, 0}, // end script
};
// Inject in script 35
kmWritePointer(0x8031DC58, smc_demo_castle_in_fail);

// Change the script used for entering Peach's Castle
kmWrite32(0x80904538, 0x38800023);

#if 0
kmCallDefCpp(0x8090CB10, int, void* obj, int world, int stage)
{
    extern int WM_StartStage(void* obj, int world, int stage);

    if (world == 0 && stage == 40) {
        // dCsSeqMng_c::ms_instance->addScriptToQueue(10, 0, 0, 128);

        // smc_demo_castle_fail
        dCsSeqMng_c::ms_instance->m_cmdIndex = 0;
        dCsSeqMng_c::ms_instance->m_script = 10;
        return 0;
    }

    return WM_StartStage(obj, world, stage);
}
#endif

#ifdef WORLDMAP_DEBUG
kmBranchDefCpp(0x800FA9D0, 0, int, int world, int stage)
{
    OSReport("GetClearStatus(): Check %02d-%02d\n", world + 1, stage + 1);
    return 1;
}
#endif
*/

/*
// Save Star Coin stuff!
kmCallDefCpp(0x80AAA364, void, int coin, int state)
{
    dScStage_c::setStarCoinState(coin, state);

    if (dInfo_c::m_startGameInfo.purpose != 0) {
        return;
    }

    if (state == 4) {
        return;
    }

    dSaveMng_c::instance()->getMj2dGame(-1)->setCollectCoin(
        dInfo_c::m_startGameInfo.world2, dInfo_c::m_startGameInfo.level2,
        1 << coin
    );
}

kmBranchDefCpp(0x8005F4CC, 0, void, void)
{
    // Restore player star timer
    for (u32 i = 0; i < 4; i++) {
        if (g_playerStarTimer[i] == 0)
            continue;

        daPlBase_c* ply = daPyMng_c::getPlayer(i);
        if (ply) {
            ply->beginStar(1, g_playerStarTimer[i]);
        }

        g_playerStarTimer[i] = 0;
    }

    // Stop P-Switch music
    SndSceneMgr::instance()->stopBgmFlag(8);
}
*/

/*
// Show Coin Battle stages properly on pause menu
extern u32 m_startGameInfo__7dInfo_c;


// Hide timer
// kmWrite32(0x80157E24, 0x60000000);

// Set time display to ---
kmBranchDefCpp(0x800E3A20, 0, void, void)
{
    u32* gameDisplay = dScStage_c::getGameDisplay();
    LytTextBox_c* timerLyt = (LytTextBox_c*) gameDisplay[0x4E0 / 4];

    timerLyt->setText(L"---", 0);
}

// Set time to 0
kmBranchDefCpp(0x800E3A00, 0, void, u8* obj, u32 time)
{
    *(u16*) (obj + 0x8) = 0;
    *(u32*) (obj + 0x4) = 0;
}

// Stub dGameDisplay_c::executeState_ProcGoalSettleUp to remove the time ->
// score sound
kmBranchDefCpp(0x801590B0, 0, void, u8* obj)
{
    // TODO: Wait for boss stages so the fanfare doesn't cut off?

    *(u32*) (obj + 0x400) = 0;

    extern u32 StateID_ProcGoalEnd__14dGameDisplay_c;

    (*(void (*)(u8*, u32*)) * (u32*) (*(u32*) (obj + 0x390) + 0x18))(
        obj + 0x390, &StateID_ProcGoalEnd__14dGameDisplay_c
    );
}
*/


/*

// Fix pointless delay during stage transitions where it waits for a fade in and
// fade out on a black screen
static void dScCrsin_c_overrideDispEndCheck(dScCrsin_c* self)
{
    if (!dScCrsin_c::m_isDispOff) {
        return self->executeState_DispEndCheck();
    }

    // Fast forward fade to opaque
    mFader_c::mFader->setStatus(mFader_c::OPAQUE);
    return dStage_c::setNextStage(0, self->mParam);
}

// Pointer to dScCrsin_c::executeState_DispEndCheck
kmWritePointer(0x8098C7D0, dScCrsin_c_overrideDispEndCheck);
// In case sinit already ran
kmWritePointer(0x809A1E08, dScCrsin_c_overrideDispEndCheck);

*/