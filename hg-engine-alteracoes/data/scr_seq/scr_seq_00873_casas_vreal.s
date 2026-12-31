.include "asm/include/interop_macros.inc"

.include "asm/include/scriptmacros.inc"
.include "asm/include/flags.inc"
.include "asm/include/soundeffects.inc"
.include "asm/include/vars.inc"

.include "asm/include/events.inc"
.include "asm/include/game_stats.inc"
.include "asm/include/maps.inc"
.include "asm/include/map_sections.inc"
.include "asm/include/movements.inc"
.include "asm/include/rankings.inc"
.include "asm/include/spawns.inc"
.include "asm/include/std_scripts.inc"
.include "asm/include/trainers.inc"

#include "constants/item.h"
#include "constants/moves.h"
#include "constants/species.h"

// Gente das sete casas de Vila Real (ficheiro 873). Textos: arquivo 570. O oleiro da uma peca de barro.
.data

scrdef scr_cvr_1
scrdef scr_cvr_2
scrdef scr_cvr_3
scrdef scr_cvr_4
scrdef scr_cvr_5
scrdef scr_cvr_6
scrdef scr_cvr_7
scrdef_end

.macro placa_scr_cvr msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_cvr_1:
	simple_npc_msg 0
	end
scr_cvr_2:
	simple_npc_msg 1
	end
scr_cvr_3:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_CHARCOAL_FROM_AZALEA_TOWN_MAN, _scr_cvr_ja
	npc_msg 2
	goto_if_no_item_space ITEM_LIGHT_CLAY, 1, _scr_cvr_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_CHARCOAL_FROM_AZALEA_TOWN_MAN
_scr_cvr_ja:
	npc_msg 7
	wait_button
	closemsg
	releaseall
	end
_scr_cvr_cheio:
	npc_msg 8
	wait_button
	closemsg
	releaseall
	end
scr_cvr_4:
	simple_npc_msg 3
	end
scr_cvr_5:
	simple_npc_msg 4
	end
scr_cvr_6:
	simple_npc_msg 5
	end
scr_cvr_7:
	simple_npc_msg 6
	end
	.balign 4
