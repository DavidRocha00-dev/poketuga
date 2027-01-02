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

// Castelo de Guimaraes e clareira da Coca (ficheiro 93; textos: arquivo 116). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_missoes_1
scrdef scr_missoes_2
scrdef scr_missoes_3
scrdef scr_missoes_4
scrdef scr_missoes_5
scrdef scr_missoes_6
scrdef scr_missoes_7
scrdef scr_missoes_8
scrdef scr_missoes_9
scrdef scr_missoes_10
scrdef_end

.macro placa_missoes msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_missoes_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set 2527, _missoes1_fim
	goto_if_defeated 227, _missoes1_premio
	goto_if_not_defeated 223, _missoes1_falta
	goto_if_not_defeated 224, _missoes1_falta
	npc_msg 0
	closemsg
	trainer_battle 227, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _missoes1_perdeu
	settrainerflag 227
_missoes1_premio:
	npc_msg 1
	get_party_count VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 6
	goto_if_ge _missoes1_cheia
	give_mon SPECIES_SKIDDO, 10, 0, 0, 0, VAR_SPECIAL_RESULT
	setflag 2527
	buffer_players_name 0
	play_fanfare SEQ_ME_POKEGET
	npc_msg 2
	wait_fanfare
	npc_msg 3
	wait_button
	closemsg
	releaseall
	end
_missoes1_cheia:
	npc_msg 4
	wait_button
	closemsg
	releaseall
	end
_missoes1_falta:
	npc_msg 5
	wait_button
	closemsg
	releaseall
	end
_missoes1_fim:
	npc_msg 6
	wait_button
	closemsg
	releaseall
	end
_missoes1_perdeu:
	white_out
	releaseall
	end
scr_missoes_2:
	play_se SEQ_SE_DP_SELECT
	lockall
	npc_msg 7
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _missoes2_nao
	closemsg
	play_se SEQ_SE_GS_KI_UGOKU
	screen_shake 2, 0, 6, 2
	wait 20, VAR_SPECIAL_RESULT
	play_se SEQ_SE_DP_KAIDAN2
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	warp 332, 0, 48, 18, 0
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
_missoes2_nao:
	closemsg
	releaseall
	end
scr_missoes_3:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 8
	play_cry SPECIES_RABOOT, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_RABOOT, 10, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag 2528
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _missoes3_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _missoes3_foi
	setflag 2529
_missoes3_foi:
	hide_person 3
	releaseall
	end
_missoes3_perdeu:
	white_out
	releaseall
	end
scr_missoes_4:
	placa_missoes 9
scr_missoes_5:
	simple_npc_msg 10
	end
scr_missoes_6:
	simple_npc_msg 11
	end
scr_missoes_7:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set 2539, _missoes7_premio
	count_badges VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_lt _missoes7_cedo
	npc_msg 12
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _missoes7_nao
	closemsg
	multi_battle 675, 228, 499, 1
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _missoes7_perdeu
	setflag 2539
	npc_msg 13
	wait_button
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	hide_person 1
	hide_person 2
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	play_cry SPECIES_FLYGON, 0
	wait_cry
	npc_msg 14
	wait_button
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	hide_person 0
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
_missoes7_premio:
	npc_msg 15
	get_party_count VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 6
	goto_if_ge _missoes7_cheia
	give_mon SPECIES_DRATINI, 15, 0, 0, 0, VAR_SPECIAL_RESULT
	setflag 2540
	buffer_players_name 0
	play_fanfare SEQ_ME_POKEGET
	npc_msg 16
	wait_fanfare
	npc_msg 17
	wait_button
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	hide_person 3
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
_missoes7_cheia:
	npc_msg 18
	wait_button
	closemsg
	releaseall
	end
_missoes7_cedo:
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
_missoes7_nao:
	npc_msg 20
	wait_button
	closemsg
	releaseall
	end
_missoes7_perdeu:
	white_out
	releaseall
	end
scr_missoes_8:
	simple_npc_msg 21
	end
scr_missoes_9:
	simple_npc_msg 22
	end
scr_missoes_10:
	simple_npc_msg 23
	end
	.balign 4
