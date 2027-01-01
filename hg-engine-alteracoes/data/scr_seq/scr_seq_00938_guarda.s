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

// Guarda: ruas, casas, Leonor e casas de passagem (ficheiro 938; textos: arquivo 626). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_guarda_1
scrdef scr_guarda_2
scrdef scr_guarda_3
scrdef scr_guarda_4
scrdef scr_guarda_5
scrdef scr_guarda_6
scrdef scr_guarda_7
scrdef scr_guarda_8
scrdef scr_guarda_9
scrdef scr_guarda_10
scrdef scr_guarda_11
scrdef scr_guarda_12
scrdef scr_guarda_13
scrdef scr_guarda_14
scrdef scr_guarda_15
scrdef scr_guarda_16
scrdef scr_guarda_17
scrdef scr_guarda_18
scrdef scr_guarda_19
scrdef scr_guarda_20
scrdef scr_guarda_21
scrdef scr_guarda_22
scrdef scr_guarda_23
scrdef scr_guarda_24
scrdef scr_guarda_25
scrdef scr_guarda_26
scrdef scr_guarda_27
scrdef scr_guarda_28
scrdef scr_guarda_29
scrdef scr_guarda_30
scrdef scr_guarda_31
scrdef scr_guarda_32
scrdef scr_guarda_33
scrdef scr_guarda_34
scrdef scr_guarda_35
scrdef scr_guarda_36
scrdef scr_guarda_37
scrdef scr_guarda_38
scrdef scr_guarda_39
scrdef scr_guarda_40
scrdef scr_guarda_41
scrdef scr_guarda_42
scrdef scr_guarda_43
scrdef scr_guarda_44
scrdef_end

.macro placa_guarda msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_guarda_1:
	placa_guarda 0
scr_guarda_2:
	placa_guarda 1
scr_guarda_3:
	placa_guarda 2
scr_guarda_4:
	placa_guarda 3
scr_guarda_5:
	placa_guarda 4
scr_guarda_6:
	placa_guarda 5
scr_guarda_7:
	placa_guarda 6
scr_guarda_8:
	placa_guarda 7
scr_guarda_9:
	placa_guarda 8
scr_guarda_10:
	placa_guarda 9
scr_guarda_11:
	placa_guarda 10
scr_guarda_12:
	placa_guarda 11
scr_guarda_13:
	simple_npc_msg 12
	end
scr_guarda_14:
	simple_npc_msg 13
	end
scr_guarda_15:
	simple_npc_msg 14
	end
scr_guarda_16:
	simple_npc_msg 15
	end
scr_guarda_17:
	simple_npc_msg 16
	end
scr_guarda_18:
	simple_npc_msg 17
	end
scr_guarda_19:
	simple_npc_msg 18
	end
scr_guarda_20:
	simple_npc_msg 19
	end
scr_guarda_21:
	simple_npc_msg 20
	end
scr_guarda_22:
	simple_npc_msg 21
	end
scr_guarda_23:
	simple_npc_msg 22
	end
scr_guarda_24:
	simple_npc_msg 23
	end
scr_guarda_25:
	simple_npc_msg 24
	end
scr_guarda_26:
	simple_npc_msg 25
	end
scr_guarda_27:
	simple_npc_msg 26
	end
scr_guarda_28:
	simple_npc_msg 27
	end
scr_guarda_29:
	simple_npc_msg 28
	end
scr_guarda_30:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_BLACK_BELT_FROM_WESLEY, _guarda30_ja
	npc_msg 29
	goto_if_no_item_space ITEM_NEVER_MELT_ICE, 1, _guarda30_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_BLACK_BELT_FROM_WESLEY
_guarda30_ja:
	npc_msg 30
	wait_button
	closemsg
	releaseall
	end
_guarda30_cheio:
	npc_msg 31
	wait_button
	closemsg
	releaseall
	end
scr_guarda_31:
	simple_npc_msg 32
	end
scr_guarda_32:
	simple_npc_msg 33
	end
scr_guarda_33:
	simple_npc_msg 34
	end
scr_guarda_34:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_LUCKY_PUNCH_FROM_ROUTE_14_WOMAN, _guarda34_ja
	npc_msg 35
	goto_if_no_item_space ITEM_MAX_ETHER, 1, _guarda34_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_LUCKY_PUNCH_FROM_ROUTE_14_WOMAN
_guarda34_ja:
	npc_msg 36
	wait_button
	closemsg
	releaseall
	end
_guarda34_cheio:
	npc_msg 37
	wait_button
	closemsg
	releaseall
	end
scr_guarda_35:
	simple_npc_msg 38
	end
scr_guarda_36:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_NUGGET_FROM_ROUTE_2_MAN, _guarda36_ja
	npc_msg 39
	goto_if_no_item_space ITEM_SOOTHE_BELL, 1, _guarda36_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_NUGGET_FROM_ROUTE_2_MAN
_guarda36_ja:
	npc_msg 40
	wait_button
	closemsg
	releaseall
	end
_guarda36_cheio:
	npc_msg 41
	wait_button
	closemsg
	releaseall
	end
scr_guarda_37:
	simple_npc_msg 42
	end
scr_guarda_38:
	simple_npc_msg 43
	end
scr_guarda_39:
	simple_npc_msg 44
	end
scr_guarda_40:
	simple_npc_msg 45
	end
scr_guarda_41:
	simple_npc_msg 46
	end
scr_guarda_42:
	simple_npc_msg 47
	end
scr_guarda_43:
	simple_npc_msg 48
	end
scr_guarda_44:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_NUGGET_FROM_ACE_TRAINER_M_KEVIN, _guarda44_depois
	goto_if_defeated 71, _guarda44_premio
	npc_msg 49
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _guarda44_nao
	closemsg
	trainer_battle 71, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _guarda44_perdeu
	settrainerflag 71
_guarda44_premio:
	npc_msg 51
	goto_if_no_item_space ITEM_SCOPE_LENS, 1, _guarda44_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_NUGGET_FROM_ACE_TRAINER_M_KEVIN
_guarda44_depois:
	npc_msg 52
	wait_button
	closemsg
	releaseall
	end
_guarda44_nao:
	npc_msg 50
	wait_button
	closemsg
	releaseall
	end
_guarda44_cheio:
	npc_msg 53
	wait_button
	closemsg
	releaseall
	end
_guarda44_perdeu:
	white_out
	releaseall
	end
	.balign 4
