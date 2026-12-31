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

// Ginasio de Braganca. O chao invisivel e do jogo original: quem sai do caminho volta a entrada (ficheiro 922; textos: arquivo 614). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_gin2_1
scrdef scr_gin2_2
scrdef scr_gin2_3
scrdef scr_gin2_4
scrdef scr_gin2_5
scrdef scr_gin2_6
scrdef_end

.macro placa_gin2 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_gin2_1:
	ecruteak_gym_init
	end
scr_gin2_2:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_HIVE, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin22_ja
	npc_msg 0
	closemsg
	trainer_battle 31, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _gin22_perdeu
	give_badge BADGE_HIVE
	add_special_game_stat 22
	settrainerflag 88
	settrainerflag 89
	settrainerflag 87
	settrainerflag 82
	npc_msg 1
	buffer_players_name 0
	npc_msg 2
	play_fanfare SEQ_ME_BADGE
	wait_fanfare
	npc_msg 3
	goto _gin22_tm
_gin22_ja:
	goto_if_set FLAG_GOT_TM30_FROM_MORTY, _gin22_depois
_gin22_tm:
	goto_if_no_item_space ITEM_TM061, 1, _gin22_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM30_FROM_MORTY
	npc_msg 4
	goto _gin22_fim
_gin22_depois:
	npc_msg 5
	goto _gin22_fim
_gin22_cheio:
	npc_msg 6
_gin22_fim:
	wait_button
	closemsg
	releaseall
	end
_gin22_perdeu:
	white_out
	releaseall
	end
scr_gin2_3:
	scrcmd_609
	lockall
	play_se SEQ_SE_DP_GYURU
	apply_movement obj_player, _gin23_roda
	wait_movement
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	warp MAP_T27GYM0101, 0, 16, 49, DIR_NORTH
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
	.balign 4
_gin23_roda:
	step 1, 2
	step 2, 2
	step 0, 2
	step 3, 2
	step 1, 2
	step 2, 2
	step 0, 2
	step 3, 2
	step 1, 2
	step 2, 2
	step 0, 2
	step 3, 2
	step 69, 0
	step_end
	.balign 4
scr_gin2_4:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_HIVE, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin24_ja
	npc_msg 7
	wait_button
	closemsg
	releaseall
	end
_gin24_ja:
	npc_msg 8
	wait_button
	closemsg
	releaseall
	end
scr_gin2_5:
	setvar VAR_UNK_4079, 1
	end
scr_gin2_6:
	placa_gin2 9
	.balign 4
