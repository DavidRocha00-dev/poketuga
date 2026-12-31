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

// Porto e Gaia: ruas, casas e casa de passagem (ficheiro 911; textos: arquivo 604). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_porto_1
scrdef scr_porto_2
scrdef scr_porto_3
scrdef scr_porto_4
scrdef scr_porto_5
scrdef scr_porto_6
scrdef scr_porto_7
scrdef scr_porto_8
scrdef scr_porto_9
scrdef scr_porto_10
scrdef scr_porto_11
scrdef scr_porto_12
scrdef scr_porto_13
scrdef scr_porto_14
scrdef scr_porto_15
scrdef scr_porto_16
scrdef scr_porto_17
scrdef scr_porto_18
scrdef scr_porto_19
scrdef scr_porto_20
scrdef scr_porto_21
scrdef scr_porto_22
scrdef scr_porto_23
scrdef scr_porto_24
scrdef scr_porto_25
scrdef scr_porto_26
scrdef scr_porto_27
scrdef scr_porto_28
scrdef scr_porto_29
scrdef scr_porto_30
scrdef scr_porto_31
scrdef scr_porto_32
scrdef scr_porto_33
scrdef scr_porto_34
scrdef scr_porto_35
scrdef scr_porto_36
scrdef scr_porto_37
scrdef scr_porto_38
scrdef scr_porto_39
scrdef scr_porto_40
scrdef scr_porto_41
scrdef scr_porto_42
scrdef scr_porto_43
scrdef scr_porto_44
scrdef scr_porto_45
scrdef scr_porto_46
scrdef scr_porto_47
scrdef scr_porto_48
scrdef scr_porto_49
scrdef scr_porto_50
scrdef scr_porto_51
scrdef scr_porto_52
scrdef scr_porto_53
scrdef scr_porto_54
scrdef scr_porto_55
scrdef scr_porto_56
scrdef scr_porto_57
scrdef scr_porto_58
scrdef scr_porto_59
scrdef scr_porto_60
scrdef scr_porto_61
scrdef_end

.macro placa_porto msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_porto_1:
	placa_porto 0
scr_porto_2:
	placa_porto 1
scr_porto_3:
	placa_porto 2
scr_porto_4:
	placa_porto 3
scr_porto_5:
	placa_porto 4
scr_porto_6:
	placa_porto 5
scr_porto_7:
	placa_porto 6
scr_porto_8:
	placa_porto 7
scr_porto_9:
	placa_porto 8
scr_porto_10:
	placa_porto 9
scr_porto_11:
	placa_porto 10
scr_porto_12:
	placa_porto 11
scr_porto_13:
	placa_porto 12
scr_porto_14:
	placa_porto 13
scr_porto_15:
	simple_npc_msg 14
	end
scr_porto_16:
	simple_npc_msg 15
	end
scr_porto_17:
	simple_npc_msg 16
	end
scr_porto_18:
	simple_npc_msg 17
	end
scr_porto_19:
	simple_npc_msg 18
	end
scr_porto_20:
	simple_npc_msg 19
	end
scr_porto_21:
	simple_npc_msg 20
	end
scr_porto_22:
	simple_npc_msg 21
	end
scr_porto_23:
	simple_npc_msg 22
	end
scr_porto_24:
	simple_npc_msg 23
	end
scr_porto_25:
	simple_npc_msg 24
	end
scr_porto_26:
	simple_npc_msg 25
	end
scr_porto_27:
	simple_npc_msg 26
	end
scr_porto_28:
	simple_npc_msg 27
	end
scr_porto_29:
	simple_npc_msg 28
	end
scr_porto_30:
	simple_npc_msg 29
	end
scr_porto_31:
	simple_npc_msg 30
	end
scr_porto_32:
	simple_npc_msg 31
	end
scr_porto_33:
	simple_npc_msg 32
	end
scr_porto_34:
	simple_npc_msg 33
	end
scr_porto_35:
	simple_npc_msg 34
	end
scr_porto_36:
	simple_npc_msg 35
	end
scr_porto_37:
	simple_npc_msg 36
	end
scr_porto_38:
	simple_npc_msg 37
	end
scr_porto_39:
	simple_npc_msg 38
	end
scr_porto_40:
	simple_npc_msg 39
	end
scr_porto_41:
	simple_npc_msg 40
	end
scr_porto_42:
	simple_npc_msg 41
	end
scr_porto_43:
	simple_npc_msg 42
	end
scr_porto_44:
	simple_npc_msg 43
	end
scr_porto_45:
	simple_npc_msg 44
	end
scr_porto_46:
	simple_npc_msg 45
	end
scr_porto_47:
	simple_npc_msg 46
	end
scr_porto_48:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_BLACKGLASSES_FROM_DARK_CAVE_MAN, _porto48_ja
	npc_msg 47
	goto_if_no_item_space ITEM_BLACK_GLASSES, 1, _porto48_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_BLACKGLASSES_FROM_DARK_CAVE_MAN
_porto48_ja:
	npc_msg 48
	wait_button
	closemsg
	releaseall
	end
_porto48_cheio:
	npc_msg 49
	wait_button
	closemsg
	releaseall
	end
scr_porto_49:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TWISTEDSPOON_FROM_TUSCANY, _porto49_ja
	npc_msg 50
	goto_if_no_item_space ITEM_TWISTED_SPOON, 1, _porto49_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TWISTEDSPOON_FROM_TUSCANY
_porto49_ja:
	npc_msg 51
	wait_button
	closemsg
	releaseall
	end
_porto49_cheio:
	npc_msg 52
	wait_button
	closemsg
	releaseall
	end
scr_porto_50:
	simple_npc_msg 53
	end
scr_porto_51:
	simple_npc_msg 54
	end
scr_porto_52:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 55
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _porto52_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 56
	wait_button
	closemsg
	releaseall
	end
_porto52_nao:
	npc_msg 57
	wait_button
	closemsg
	releaseall
	end
scr_porto_53:
	simple_npc_msg 58
	end
scr_porto_54:
	simple_npc_msg 59
	end
scr_porto_55:
	simple_npc_msg 60
	end
scr_porto_56:
	simple_npc_msg 61
	end
scr_porto_57:
	simple_npc_msg 62
	end
scr_porto_58:
	simple_npc_msg 63
	end
scr_porto_59:
	simple_npc_msg 64
	end
scr_porto_60:
	simple_npc_msg 65
	end
scr_porto_61:
	simple_npc_msg 66
	end
	.balign 4
