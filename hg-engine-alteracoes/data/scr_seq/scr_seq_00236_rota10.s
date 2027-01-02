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

// Rota 10: estrada, estacao, termas e casa de passagem de Viseu (ficheiro 236; textos: arquivo 383). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota10_1
scrdef scr_rota10_2
scrdef scr_rota10_3
scrdef scr_rota10_4
scrdef scr_rota10_5
scrdef scr_rota10_6
scrdef scr_rota10_7
scrdef scr_rota10_8
scrdef scr_rota10_9
scrdef scr_rota10_10
scrdef scr_rota10_11
scrdef scr_rota10_12
scrdef scr_rota10_13
scrdef scr_rota10_14
scrdef scr_rota10_15
scrdef scr_rota10_16
scrdef scr_rota10_17
scrdef scr_rota10_18
scrdef scr_rota10_19
scrdef scr_rota10_20
scrdef scr_rota10_21
scrdef scr_rota10_22
scrdef scr_rota10_23
scrdef_end

.macro placa_rota10 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota10_1:
	placa_rota10 0
scr_rota10_2:
	placa_rota10 1
scr_rota10_3:
	placa_rota10 2
scr_rota10_4:
	placa_rota10 3
scr_rota10_5:
	placa_rota10 4
scr_rota10_6:
	placa_rota10 5
scr_rota10_7:
	placa_rota10 6
scr_rota10_8:
	placa_rota10 7
scr_rota10_9:
	placa_rota10 8
scr_rota10_10:
	simple_npc_msg 9
	end
scr_rota10_11:
	simple_npc_msg 10
	end
scr_rota10_12:
	simple_npc_msg 11
	end
scr_rota10_13:
	simple_npc_msg 12
	end
scr_rota10_14:
	simple_npc_msg 13
	end
scr_rota10_15:
	simple_npc_msg 14
	end
scr_rota10_16:
	simple_npc_msg 15
	end
scr_rota10_17:
	simple_npc_msg 16
	end
scr_rota10_18:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_UPGRADE_FROM_SAFFRON_CITY_GUARD, _rota1018_ja
	npc_msg 17
	goto_if_no_item_space ITEM_METAL_COAT, 1, _rota1018_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_UPGRADE_FROM_SAFFRON_CITY_GUARD
_rota1018_ja:
	npc_msg 18
	wait_button
	closemsg
	releaseall
	end
_rota1018_cheio:
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
scr_rota10_19:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 20
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota1019_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 21
	wait_button
	closemsg
	releaseall
	end
_rota1019_nao:
	npc_msg 22
	wait_button
	closemsg
	releaseall
	end
scr_rota10_20:
	simple_npc_msg 23
	end
scr_rota10_21:
	simple_npc_msg 24
	end
scr_rota10_22:
	simple_npc_msg 25
	end
scr_rota10_23:
	play_se SEQ_SE_DP_SELECT
	lockall
	npc_msg 26
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota1023_nao
	closemsg
	play_se SEQ_SE_GS_KI_UGOKU
	wait 30, VAR_SPECIAL_RESULT
	GetHour VAR_SPECIAL_x8000
	compare VAR_SPECIAL_x8000, 20
	goto_if_ge _rota1023_horas
	compare VAR_SPECIAL_x8000, 4
	goto_if_lt _rota1023_horas
	goto _rota1023_cedo
_rota1023_horas:
	random VAR_SPECIAL_RESULT, 6
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota1023_nada
	play_cry SPECIES_KLEFKI, 0
	wait_cry
	wild_battle SPECIES_KLEFKI, 27, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _rota1023_perdeu
	releaseall
	end
_rota1023_perdeu:
	white_out
	releaseall
	end
_rota1023_nao:
	closemsg
	releaseall
	end
_rota1023_nada:
	npc_msg 27
	wait_button
	closemsg
	releaseall
	end
_rota1023_cedo:
	npc_msg 28
	wait_button
	closemsg
	releaseall
	end
	.balign 4
