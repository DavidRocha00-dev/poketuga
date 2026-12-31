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

// Ginasio do Porto (ficheiro 913; textos: arquivo 606). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_gin3_1
scrdef scr_gin3_2
scrdef scr_gin3_3
scrdef_end

.macro placa_gin3 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_gin3_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_PLAIN, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin31_ja
	npc_msg 0
	closemsg
	trainer_battle 33, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _gin31_perdeu
	give_badge BADGE_PLAIN
	add_special_game_stat 22
	settrainerflag 566
	settrainerflag 567
	npc_msg 1
	buffer_players_name 0
	npc_msg 2
	play_fanfare SEQ_ME_BADGE
	wait_fanfare
	npc_msg 3
	goto _gin31_tm
_gin31_ja:
	goto_if_set FLAG_GOT_TM23_FROM_JASMINE, _gin31_depois
_gin31_tm:
	goto_if_no_item_space ITEM_TM023, 1, _gin31_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM23_FROM_JASMINE
	npc_msg 4
	goto _gin31_fim
_gin31_depois:
	npc_msg 5
	goto _gin31_fim
_gin31_cheio:
	npc_msg 6
_gin31_fim:
	wait_button
	closemsg
	releaseall
	end
_gin31_perdeu:
	white_out
	releaseall
	end
scr_gin3_2:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_PLAIN, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin32_ja
	npc_msg 7
	wait_button
	closemsg
	releaseall
	end
_gin32_ja:
	npc_msg 8
	wait_button
	closemsg
	releaseall
	end
scr_gin3_3:
	placa_gin3 9
	.balign 4
