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

// Palacio de Mateus (ficheiro 874): a dona da casa premeia quem vence os tres da sala. Textos: arquivo 571.
.data

scrdef scr_mat_1
scrdef_end

.macro placa_scr_mat msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_mat_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM12_FROM_ILEX_FOREST_GATE_WOMAN, _scr_mat_ja
	goto_if_not_defeated 37, _scr_mat_falta
	goto_if_not_defeated 45, _scr_mat_falta
	goto_if_not_defeated 401, _scr_mat_falta
	npc_msg 1
	goto_if_no_item_space ITEM_QUICK_CLAW, 1, _scr_mat_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM12_FROM_ILEX_FOREST_GATE_WOMAN
_scr_mat_ja:
	npc_msg 2
	wait_button
	closemsg
	releaseall
	end
_scr_mat_cheio:
	npc_msg 3
	wait_button
	closemsg
	releaseall
	end
_scr_mat_falta:
	npc_msg 0
	wait_button
	closemsg
	releaseall
	end
	.balign 4
