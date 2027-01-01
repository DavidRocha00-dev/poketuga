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

// Ginasio da Guarda, primeira sala (ficheiro 934; textos: arquivo 623). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_gin5a_1
scrdef scr_gin5a_2
scrdef_end

.macro placa_gin5a msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_gin5a_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_GLACIER, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin5a1_ja
	npc_msg 0
	wait_button
	closemsg
	releaseall
	end
_gin5a1_ja:
	npc_msg 1
	wait_button
	closemsg
	releaseall
	end
scr_gin5a_2:
	placa_gin5a 2
	.balign 4
