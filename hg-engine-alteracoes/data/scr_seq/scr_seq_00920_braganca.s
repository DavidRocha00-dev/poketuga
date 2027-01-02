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

// Braganca: rua, casas e casa de passagem (ficheiro 920; textos: arquivo 612). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_braganca_1
scrdef scr_braganca_2
scrdef scr_braganca_3
scrdef scr_braganca_4
scrdef scr_braganca_5
scrdef scr_braganca_6
scrdef scr_braganca_7
scrdef scr_braganca_8
scrdef scr_braganca_9
scrdef scr_braganca_10
scrdef scr_braganca_11
scrdef scr_braganca_12
scrdef scr_braganca_13
scrdef scr_braganca_14
scrdef scr_braganca_15
scrdef scr_braganca_16
scrdef scr_braganca_17
scrdef scr_braganca_18
scrdef scr_braganca_19
scrdef scr_braganca_20
scrdef scr_braganca_21
scrdef scr_braganca_22
scrdef scr_braganca_23
scrdef scr_braganca_24
scrdef scr_braganca_25
scrdef scr_braganca_26
scrdef scr_braganca_27
scrdef scr_braganca_28
scrdef scr_braganca_29
scrdef scr_braganca_30
scrdef scr_braganca_31
scrdef scr_braganca_32
scrdef_end

.macro placa_braganca msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_braganca_1:
	placa_braganca 0
scr_braganca_2:
	placa_braganca 1
scr_braganca_3:
	placa_braganca 2
scr_braganca_4:
	placa_braganca 3
scr_braganca_5:
	placa_braganca 4
scr_braganca_6:
	placa_braganca 5
scr_braganca_7:
	placa_braganca 6
scr_braganca_8:
	simple_npc_msg 7
	end
scr_braganca_9:
	simple_npc_msg 8
	end
scr_braganca_10:
	simple_npc_msg 9
	end
scr_braganca_11:
	simple_npc_msg 10
	end
scr_braganca_12:
	simple_npc_msg 11
	end
scr_braganca_13:
	simple_npc_msg 12
	end
scr_braganca_14:
	simple_npc_msg 13
	end
scr_braganca_15:
	simple_npc_msg 14
	end
scr_braganca_16:
	simple_npc_msg 15
	end
scr_braganca_17:
	simple_npc_msg 16
	end
scr_braganca_18:
	simple_npc_msg 17
	end
scr_braganca_19:
	simple_npc_msg 18
	end
scr_braganca_20:
	simple_npc_msg 19
	end
scr_braganca_21:
	simple_npc_msg 20
	end
scr_braganca_22:
	simple_npc_msg 21
	end
scr_braganca_23:
	simple_npc_msg 22
	end
scr_braganca_24:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM37_FROM_ROUTE_27_WOMAN, _braganca24_ja
	npc_msg 23
	goto_if_no_item_space ITEM_LEFTOVERS, 1, _braganca24_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM37_FROM_ROUTE_27_WOMAN
_braganca24_ja:
	npc_msg 24
	wait_button
	closemsg
	releaseall
	end
_braganca24_cheio:
	npc_msg 25
	wait_button
	closemsg
	releaseall
	end
scr_braganca_25:
	simple_npc_msg 26
	end
scr_braganca_26:
	simple_npc_msg 27
	end
scr_braganca_27:
	simple_npc_msg 28
	end
scr_braganca_28:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_SPELL_TAG_FROM_CELADON_CITY_MAN, _braganca28_ja
	npc_msg 29
	goto_if_no_item_space ITEM_SPELL_TAG, 1, _braganca28_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_SPELL_TAG_FROM_CELADON_CITY_MAN
_braganca28_ja:
	npc_msg 30
	wait_button
	closemsg
	releaseall
	end
_braganca28_cheio:
	npc_msg 31
	wait_button
	closemsg
	releaseall
	end
scr_braganca_29:
	simple_npc_msg 32
	end
scr_braganca_30:
	simple_npc_msg 33
	end
scr_braganca_31:
	simple_npc_msg 34
	end
scr_braganca_32:
	play_se SEQ_SE_DP_SELECT
	lockall
	npc_msg 35
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _braganca32_nao
	closemsg
	play_se SEQ_SE_GS_KI_UGOKU
	wait 30, VAR_SPECIAL_RESULT
	GetHour VAR_SPECIAL_x8000
	compare VAR_SPECIAL_x8000, 20
	goto_if_ge _braganca32_cedo
	compare VAR_SPECIAL_x8000, 4
	goto_if_lt _braganca32_cedo
	random VAR_SPECIAL_RESULT, 3
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _braganca32_nada
	play_cry SPECIES_HONEDGE, 0
	wait_cry
	wild_battle SPECIES_HONEDGE, 14, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _braganca32_perdeu
	releaseall
	end
_braganca32_perdeu:
	white_out
	releaseall
	end
_braganca32_nao:
	closemsg
	releaseall
	end
_braganca32_nada:
	npc_msg 36
	wait_button
	closemsg
	releaseall
	end
_braganca32_cedo:
	npc_msg 37
	wait_button
	closemsg
	releaseall
	end
	.balign 4
