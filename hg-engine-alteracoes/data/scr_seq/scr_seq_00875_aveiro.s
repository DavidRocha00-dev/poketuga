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

// Aveiro: ruas, casas, barco e casas de passagem (ficheiro 875; textos: arquivo 572). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_aveiro_1
scrdef scr_aveiro_2
scrdef scr_aveiro_3
scrdef scr_aveiro_4
scrdef scr_aveiro_5
scrdef scr_aveiro_6
scrdef scr_aveiro_7
scrdef scr_aveiro_8
scrdef scr_aveiro_9
scrdef scr_aveiro_10
scrdef scr_aveiro_11
scrdef scr_aveiro_12
scrdef scr_aveiro_13
scrdef scr_aveiro_14
scrdef scr_aveiro_15
scrdef scr_aveiro_16
scrdef scr_aveiro_17
scrdef scr_aveiro_18
scrdef scr_aveiro_19
scrdef scr_aveiro_20
scrdef scr_aveiro_21
scrdef scr_aveiro_22
scrdef scr_aveiro_23
scrdef scr_aveiro_24
scrdef scr_aveiro_25
scrdef scr_aveiro_26
scrdef scr_aveiro_27
scrdef scr_aveiro_28
scrdef scr_aveiro_29
scrdef scr_aveiro_30
scrdef scr_aveiro_31
scrdef scr_aveiro_32
scrdef scr_aveiro_33
scrdef scr_aveiro_34
scrdef scr_aveiro_35
scrdef scr_aveiro_36
scrdef scr_aveiro_37
scrdef scr_aveiro_38
scrdef scr_aveiro_39
scrdef scr_aveiro_40
scrdef scr_aveiro_41
scrdef scr_aveiro_42
scrdef scr_aveiro_43
scrdef scr_aveiro_44
scrdef scr_aveiro_45
scrdef scr_aveiro_46
scrdef scr_aveiro_47
scrdef scr_aveiro_48
scrdef scr_aveiro_49
scrdef scr_aveiro_50
scrdef scr_aveiro_51
scrdef scr_aveiro_52
scrdef scr_aveiro_53
scrdef scr_aveiro_54
scrdef scr_aveiro_55
scrdef scr_aveiro_56
scrdef scr_aveiro_57
scrdef scr_aveiro_58
scrdef scr_aveiro_59
scrdef scr_aveiro_60
scrdef scr_aveiro_61
scrdef_end

.macro placa_aveiro msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_aveiro_1:
	placa_aveiro 0
scr_aveiro_2:
	placa_aveiro 1
scr_aveiro_3:
	placa_aveiro 2
scr_aveiro_4:
	placa_aveiro 3
scr_aveiro_5:
	placa_aveiro 4
scr_aveiro_6:
	placa_aveiro 5
scr_aveiro_7:
	placa_aveiro 6
scr_aveiro_8:
	placa_aveiro 7
scr_aveiro_9:
	placa_aveiro 8
scr_aveiro_10:
	placa_aveiro 9
scr_aveiro_11:
	placa_aveiro 10
scr_aveiro_12:
	placa_aveiro 11
scr_aveiro_13:
	placa_aveiro 12
scr_aveiro_14:
	placa_aveiro 13
scr_aveiro_15:
	simple_npc_msg 14
	end
scr_aveiro_16:
	simple_npc_msg 15
	end
scr_aveiro_17:
	simple_npc_msg 16
	end
scr_aveiro_18:
	simple_npc_msg 17
	end
scr_aveiro_19:
	simple_npc_msg 18
	end
scr_aveiro_20:
	simple_npc_msg 19
	end
scr_aveiro_21:
	simple_npc_msg 20
	end
scr_aveiro_22:
	simple_npc_msg 21
	end
scr_aveiro_23:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 22
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _aveiro23_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_se SEQ_SE_DP_SHIP03
	warp MAP_T24, 0, 112, 284, 3
	wait_se SEQ_SE_DP_SHIP03
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
_aveiro23_nao:
	npc_msg 23
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_24:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 24
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _aveiro24_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_se SEQ_SE_DP_SHIP03
	warp MAP_T24, 0, 108, 269, 0
	wait_se SEQ_SE_DP_SHIP03
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
_aveiro24_nao:
	npc_msg 25
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_25:
	simple_npc_msg 26
	end
scr_aveiro_26:
	simple_npc_msg 27
	end
scr_aveiro_27:
	simple_npc_msg 28
	end
scr_aveiro_28:
	simple_npc_msg 29
	end
scr_aveiro_29:
	simple_npc_msg 30
	end
scr_aveiro_30:
	simple_npc_msg 31
	end
scr_aveiro_31:
	simple_npc_msg 32
	end
scr_aveiro_32:
	simple_npc_msg 33
	end
scr_aveiro_33:
	simple_npc_msg 34
	end
scr_aveiro_34:
	simple_npc_msg 35
	end
scr_aveiro_35:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 36
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _aveiro35_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 37
	wait_button
	closemsg
	releaseall
	end
_aveiro35_nao:
	npc_msg 38
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_36:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_QUICK_CLAW_FROM_NATIONAL_PARK_WOMAN, _aveiro36_ja
	npc_msg 39
	goto_if_no_item_space ITEM_QUICK_CLAW, 1, _aveiro36_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_QUICK_CLAW_FROM_NATIONAL_PARK_WOMAN
_aveiro36_ja:
	npc_msg 40
	wait_button
	closemsg
	releaseall
	end
_aveiro36_cheio:
	npc_msg 41
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_37:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_GOOD_ROD, _aveiro37_ja
	npc_msg 42
	goto_if_no_item_space ITEM_GOOD_ROD, 1, _aveiro37_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_GOOD_ROD
_aveiro37_ja:
	npc_msg 43
	wait_button
	closemsg
	releaseall
	end
_aveiro37_cheio:
	npc_msg 44
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_38:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_CLEANSE_TAG_FROM_ROUTE_5_GRANDMA, _aveiro38_ja
	npc_msg 45
	goto_if_no_item_space ITEM_CLEANSE_TAG, 1, _aveiro38_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_CLEANSE_TAG_FROM_ROUTE_5_GRANDMA
_aveiro38_ja:
	npc_msg 46
	wait_button
	closemsg
	releaseall
	end
_aveiro38_cheio:
	npc_msg 47
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_39:
	simple_npc_msg 48
	end
scr_aveiro_40:
	simple_npc_msg 49
	end
scr_aveiro_41:
	simple_npc_msg 50
	end
scr_aveiro_42:
	simple_npc_msg 51
	end
scr_aveiro_43:
	simple_npc_msg 52
	end
scr_aveiro_44:
	simple_npc_msg 53
	end
scr_aveiro_45:
	simple_npc_msg 54
	end
scr_aveiro_46:
	simple_npc_msg 55
	end
scr_aveiro_47:
	simple_npc_msg 56
	end
scr_aveiro_48:
	simple_npc_msg 57
	end
scr_aveiro_49:
	simple_npc_msg 58
	end
scr_aveiro_50:
	simple_npc_msg 59
	end
scr_aveiro_51:
	simple_npc_msg 60
	end
scr_aveiro_52:
	simple_npc_msg 61
	end
scr_aveiro_53:
	simple_npc_msg 62
	end
scr_aveiro_54:
	simple_npc_msg 63
	end
scr_aveiro_55:
	simple_npc_msg 64
	end
scr_aveiro_56:
	simple_npc_msg 65
	end
scr_aveiro_57:
	simple_npc_msg 66
	end
scr_aveiro_58:
	simple_npc_msg 67
	end
scr_aveiro_59:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 68
	play_cry SPECIES_GOOMY, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_GOOMY, 26, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag 2730
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _aveiro59_perdeu
	setflag 2532
	hide_person 20
	releaseall
	end
_aveiro59_perdeu:
	white_out
	releaseall
	end
scr_aveiro_60:
	play_se SEQ_SE_DP_SELECT
	lockall
	get_weekday VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 2
	goto_if_eq _aveiro60_roxa
	compare VAR_TEMP_x4001, 6
	goto_if_eq _aveiro60_roxa
	npc_msg 69
	wait_button
	closemsg
	releaseall
	end
_aveiro60_roxa:
	npc_msg 70
	wait_button
	closemsg
	releaseall
	end
scr_aveiro_61:
	setflag 2532
	goto_if_set 2730, _aveiro61_fim
	get_weekday VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 2
	goto_if_eq _aveiro61_roxa
	compare VAR_TEMP_x4001, 6
	goto_if_ne _aveiro61_fim
_aveiro61_roxa:
	clearflag 2532
_aveiro61_fim:
	end
	.balign 4
