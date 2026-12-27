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

