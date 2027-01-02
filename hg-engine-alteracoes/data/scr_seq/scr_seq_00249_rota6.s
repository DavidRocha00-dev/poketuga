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

// Rota 6: placas, gente, quinta e casa de passagem (ficheiro 249; textos: arquivo 396). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota6_1
scrdef scr_rota6_2
scrdef scr_rota6_3
scrdef scr_rota6_4
scrdef scr_rota6_5
scrdef scr_rota6_6
scrdef scr_rota6_7
scrdef scr_rota6_8
scrdef scr_rota6_9
scrdef scr_rota6_10
scrdef scr_rota6_11
scrdef scr_rota6_12
scrdef scr_rota6_13
scrdef scr_rota6_14
scrdef scr_rota6_15
scrdef scr_rota6_16
scrdef scr_rota6_17
scrdef scr_rota6_18
scrdef scr_rota6_19
scrdef scr_rota6_20
scrdef scr_rota6_21
scrdef_end

.macro placa_rota6 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota6_1:
	placa_rota6 0
scr_rota6_2:
	placa_rota6 1
scr_rota6_3:
	placa_rota6 2
scr_rota6_4:
	placa_rota6 3
scr_rota6_5:
	placa_rota6 4
scr_rota6_6:
	placa_rota6 5
scr_rota6_7:
	placa_rota6 6
scr_rota6_8:
	placa_rota6 7
scr_rota6_9:
	placa_rota6 8
scr_rota6_10:
	simple_npc_msg 9
	end
scr_rota6_11:
	simple_npc_msg 10
	end
scr_rota6_12:
	simple_npc_msg 11
	end
scr_rota6_13:
	simple_npc_msg 12
	end
scr_rota6_14:
	simple_npc_msg 13
	end
scr_rota6_15:
	simple_npc_msg 14
	end
scr_rota6_16:
	simple_npc_msg 15
	end
scr_rota6_17:
	simple_npc_msg 16
	end
scr_rota6_18:
	simple_npc_msg 17
	end
scr_rota6_19:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 18
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota619_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
_rota619_nao:
	npc_msg 20
	wait_button
	closemsg
	releaseall
	end
scr_rota6_20:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 21
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota620_nao
	play_cry SPECIES_SLURPUFF, 0
	wait_cry
	closemsg
	setflag 2541
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_SLURPUFF, 24, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	clearflag 2541
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _rota620_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 1
	goto_if_ne _rota620_ficou
	setflag 2530
	npc_msg 22
	wait_button
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	hide_person 20
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
_rota620_ficou:
	npc_msg 23
	wait_button
	closemsg
	releaseall
	end
_rota620_nao:
	closemsg
	releaseall
	end
_rota620_perdeu:
	white_out
	releaseall
	end
scr_rota6_21:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set 2530, _rota621_livre
	npc_msg 24
	wait_button
	closemsg
	releaseall
	end
_rota621_livre:
	npc_msg 25
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota621_nao
	get_party_count VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 6
	goto_if_ge _rota621_cheia
	give_mon SPECIES_SWIRLIX, 18, 0, 0, 0, VAR_SPECIAL_RESULT
	setflag 2531
	hide_person 21
	buffer_players_name 0
	play_fanfare SEQ_ME_POKEGET
	npc_msg 26
	wait_fanfare
	npc_msg 27
	wait_button
	closemsg
	releaseall
	end
_rota621_cheia:
	npc_msg 28
	wait_button
	closemsg
	releaseall
	end
_rota621_nao:
	npc_msg 29
	wait_button
	closemsg
	releaseall
	end
	.balign 4
