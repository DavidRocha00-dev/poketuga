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

// Rota 4, minas de Tresminas e casas (ficheiro 243; textos: arquivo 390). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota4_1
scrdef scr_rota4_2
scrdef scr_rota4_3
scrdef scr_rota4_4
scrdef scr_rota4_5
scrdef scr_rota4_6
scrdef scr_rota4_7
scrdef scr_rota4_8
scrdef scr_rota4_9
scrdef scr_rota4_10
scrdef scr_rota4_11
scrdef scr_rota4_12
scrdef scr_rota4_13
scrdef scr_rota4_14
scrdef scr_rota4_15
scrdef scr_rota4_16
scrdef scr_rota4_17
scrdef scr_rota4_18
scrdef scr_rota4_19
scrdef scr_rota4_20
scrdef scr_rota4_21
scrdef scr_rota4_22
scrdef scr_rota4_23
scrdef scr_rota4_24
scrdef scr_rota4_25
scrdef scr_rota4_26
scrdef scr_rota4_27
scrdef_end

.macro placa_rota4 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota4_1:
	placa_rota4 0
scr_rota4_2:
	placa_rota4 1
scr_rota4_3:
	placa_rota4 2
scr_rota4_4:
	placa_rota4 3
scr_rota4_5:
	placa_rota4 4
scr_rota4_6:
	placa_rota4 5
scr_rota4_7:
	placa_rota4 6
scr_rota4_8:
	placa_rota4 7
scr_rota4_9:
	simple_npc_msg 8
	end
scr_rota4_10:
	simple_npc_msg 9
	end
scr_rota4_11:
	simple_npc_msg 10
	end
scr_rota4_12:
	simple_npc_msg 11
	end
scr_rota4_13:
	simple_npc_msg 12
	end
scr_rota4_14:
	simple_npc_msg 13
	end
scr_rota4_15:
	simple_npc_msg 14
	end
scr_rota4_16:
	simple_npc_msg 15
	end
scr_rota4_17:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 16
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota417_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 17
	wait_button
	closemsg
	releaseall
	end
_rota417_nao:
	npc_msg 18
	wait_button
	closemsg
	releaseall
	end
scr_rota4_18:
	simple_npc_msg 19
	end
scr_rota4_19:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM10_FROM_LAKE_OF_RAGE_MAN, _rota419_ja
	npc_msg 20
	goto_if_no_item_space ITEM_BERRY_JUICE, 1, _rota419_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM10_FROM_LAKE_OF_RAGE_MAN
_rota419_ja:
	npc_msg 21
	wait_button
	closemsg
	releaseall
	end
_rota419_cheio:
	npc_msg 22
	wait_button
	closemsg
	releaseall
	end
scr_rota4_20:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM36_FROM_ROUTE_43_GUARD, _rota420_ja
	npc_msg 23
	goto_if_no_item_space ITEM_FOCUS_BAND, 1, _rota420_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM36_FROM_ROUTE_43_GUARD
_rota420_ja:
	npc_msg 24
	wait_button
	closemsg
	releaseall
	end
_rota420_cheio:
	npc_msg 25
	wait_button
	closemsg
	releaseall
	end
scr_rota4_21:
	simple_npc_msg 26
	end
scr_rota4_22:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM11_FROM_RADIO_TOWER_WOMAN, _rota422_ja
	npc_msg 27
	goto_if_no_item_space ITEM_ESCAPE_ROPE, 1, _rota422_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM11_FROM_RADIO_TOWER_WOMAN
_rota422_ja:
	npc_msg 28
	wait_button
	closemsg
	releaseall
	end
_rota422_cheio:
	npc_msg 29
	wait_button
	closemsg
	releaseall
	end
scr_rota4_23:
	simple_npc_msg 30
	end
scr_rota4_24:
	simple_npc_msg 31
	end
scr_rota4_25:
	simple_npc_msg 32
	end
scr_rota4_26:
	simple_npc_msg 33
	end
scr_rota4_27:
	play_se SEQ_SE_DP_SELECT
	lockall
	npc_msg 34
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota427_nao
	closemsg
	play_se SEQ_SE_GS_KI_UGOKU
	wait 30, VAR_SPECIAL_RESULT
	GetHour VAR_SPECIAL_x8000
	compare VAR_SPECIAL_x8000, 20
	goto_if_ge _rota427_cedo
	compare VAR_SPECIAL_x8000, 4
	goto_if_lt _rota427_cedo
	random VAR_SPECIAL_RESULT, 3
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota427_nada
	play_cry SPECIES_HONEDGE, 0
	wait_cry
	wild_battle SPECIES_HONEDGE, 14, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _rota427_perdeu
	releaseall
	end
_rota427_perdeu:
	white_out
	releaseall
	end
_rota427_nao:
	closemsg
	releaseall
	end
_rota427_nada:
	npc_msg 35
	wait_button
	closemsg
	releaseall
	end
_rota427_cedo:
	npc_msg 36
	wait_button
	closemsg
	releaseall
	end
	.balign 4
