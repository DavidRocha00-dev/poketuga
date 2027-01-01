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

// Ginasio de Aveiro (ficheiro 877; textos: arquivo 574). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_gin4_1
scrdef scr_gin4_2
scrdef scr_gin4_3
scrdef scr_gin4_4
scrdef_end

.macro placa_gin4 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_gin4_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	compare VAR_TEMP_x4000, 0
	goto_if_eq _gin41_agua
	check_badge BADGE_STORM, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin41_ja
	npc_msg 0
	closemsg
	trainer_battle 34, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _gin41_perdeu
	give_badge BADGE_STORM
	add_special_game_stat 22
	settrainerflag 156
	settrainerflag 157
	settrainerflag 251
	settrainerflag 159
	npc_msg 1
	buffer_players_name 0
	npc_msg 2
	play_fanfare SEQ_ME_BADGE
	wait_fanfare
	npc_msg 3
	goto _gin41_tm
_gin41_ja:
	goto_if_set FLAG_GOT_TM01_FROM_CHUCK, _gin41_depois
_gin41_tm:
	goto_if_no_item_space ITEM_TM003, 1, _gin41_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM01_FROM_CHUCK
	npc_msg 4
	goto _gin41_fim
_gin41_cheio:
	npc_msg 5
	goto _gin41_fim
_gin41_depois:
	npc_msg 6
	goto _gin41_fim
_gin41_agua:
	npc_msg 7
_gin41_fim:
	wait_button
	closemsg
	releaseall
	end
_gin41_perdeu:
	white_out
	releaseall
	end
scr_gin4_2:
	cianwood_gym_init
	clearflag FLAG_SYS_CIANWOOD_WATERFALL_DISABLE
	end
scr_gin4_3:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	compare VAR_TEMP_x4000, 0
	goto_if_ne _gin43_ja
	npc_msg 8
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _gin43_nao
	buffer_players_name 0
	npc_msg 9
	closemsg
	setflag FLAG_SYS_CIANWOOD_WATERFALL_DISABLE
	stop_se SEQ_SE_GS_N_TAKI
	play_se SEQ_SE_DP_SHIP03
	play_se SEQ_SE_GS_TAKI2
	cianwood_gym_turn_winch VAR_TEMP_x4000
	releaseall
	end
_gin43_nao:
	closemsg
	releaseall
	end
_gin43_ja:
	npc_msg 10
	wait_button
	closemsg
	releaseall
	end
scr_gin4_4:
	placa_gin4 11
	.balign 4
