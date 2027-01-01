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

// Ginasio da Guarda, sala da mestra (ficheiro 932; textos: arquivo 622). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_gin5_1
scrdef scr_gin5_2
scrdef_end

.macro placa_gin5 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_gin5_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_GLACIER, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin51_ja
	npc_msg 0
	closemsg
	trainer_battle 32, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _gin51_perdeu
	give_badge BADGE_GLACIER
	add_special_game_stat 22
	settrainerflag 480
	settrainerflag 481
	settrainerflag 482
	settrainerflag 483
	settrainerflag 484
	npc_msg 1
	buffer_players_name 0
	npc_msg 2
	play_fanfare SEQ_ME_BADGE
	wait_fanfare
	npc_msg 3
	goto _gin51_tm
_gin51_ja:
	goto_if_set FLAG_GOT_TM07_FROM_PRYCE, _gin51_depois
_gin51_tm:
	goto_if_no_item_space ITEM_TM072, 1, _gin51_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM07_FROM_PRYCE
	npc_msg 4
	goto _gin51_fim
_gin51_cheio:
	npc_msg 5
	goto _gin51_fim
_gin51_depois:
	npc_msg 6
_gin51_fim:
	wait_button
	closemsg
	releaseall
	end
_gin51_perdeu:
	white_out
	releaseall
	end
scr_gin5_2:
	end
	.balign 4
