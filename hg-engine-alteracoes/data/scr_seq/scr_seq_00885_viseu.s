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

// Viseu: ruas, casas, feira e casa de passagem (ficheiro 885; textos: arquivo 581). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_viseu_1
scrdef scr_viseu_2
scrdef scr_viseu_3
scrdef scr_viseu_4
scrdef scr_viseu_5
scrdef scr_viseu_6
scrdef scr_viseu_7
scrdef scr_viseu_8
scrdef scr_viseu_9
scrdef scr_viseu_10
scrdef scr_viseu_11
scrdef scr_viseu_12
scrdef scr_viseu_13
scrdef scr_viseu_14
scrdef scr_viseu_15
scrdef scr_viseu_16
scrdef scr_viseu_17
scrdef scr_viseu_18
scrdef scr_viseu_19
scrdef scr_viseu_20
scrdef scr_viseu_21
scrdef scr_viseu_22
scrdef scr_viseu_23
scrdef scr_viseu_24
scrdef scr_viseu_25
scrdef scr_viseu_26
scrdef scr_viseu_27
scrdef scr_viseu_28
scrdef scr_viseu_29
scrdef scr_viseu_30
scrdef scr_viseu_31
scrdef scr_viseu_32
scrdef scr_viseu_33
scrdef scr_viseu_34
scrdef scr_viseu_35
scrdef scr_viseu_36
scrdef scr_viseu_37
scrdef scr_viseu_38
scrdef scr_viseu_39
scrdef scr_viseu_40
scrdef scr_viseu_41
scrdef scr_viseu_42
scrdef scr_viseu_43
scrdef scr_viseu_44
scrdef scr_viseu_45
scrdef_end

.macro placa_viseu msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_viseu_1:
	placa_viseu 0
scr_viseu_2:
	placa_viseu 1
scr_viseu_3:
	placa_viseu 2
scr_viseu_4:
	placa_viseu 3
scr_viseu_5:
	placa_viseu 4
scr_viseu_6:
	placa_viseu 5
scr_viseu_7:
	placa_viseu 6
scr_viseu_8:
	placa_viseu 7
scr_viseu_9:
	placa_viseu 8
scr_viseu_10:
	placa_viseu 9
scr_viseu_11:
	placa_viseu 10
scr_viseu_12:
	placa_viseu 11
scr_viseu_13:
	simple_npc_msg 12
	end
scr_viseu_14:
	simple_npc_msg 13
	end
scr_viseu_15:
	simple_npc_msg 14
	end
scr_viseu_16:
	simple_npc_msg 15
	end
scr_viseu_17:
	simple_npc_msg 16
	end
scr_viseu_18:
	simple_npc_msg 17
	end
scr_viseu_19:
	simple_npc_msg 18
	end
scr_viseu_20:
	simple_npc_msg 19
	end
scr_viseu_21:
	simple_npc_msg 20
	end
scr_viseu_22:
	simple_npc_msg 21
	end
scr_viseu_23:
	simple_npc_msg 22
	end
scr_viseu_24:
	simple_npc_msg 23
	end
scr_viseu_25:
	simple_npc_msg 24
	end
scr_viseu_26:
	simple_npc_msg 25
	end
scr_viseu_27:
	simple_npc_msg 26
	end
scr_viseu_28:
	simple_npc_msg 27
	end
scr_viseu_29:
	simple_npc_msg 28
	end
scr_viseu_30:
	simple_npc_msg 29
	end
scr_viseu_31:
	simple_npc_msg 30
	end
scr_viseu_32:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 31
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _viseu32_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 32
	wait_button
	closemsg
	releaseall
	end
_viseu32_nao:
	npc_msg 33
	wait_button
	closemsg
	releaseall
	end
scr_viseu_33:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_RARE_CANDY_FROM_FAN_CLUB_CHAIRMAN, _viseu33_ja
	npc_msg 34
	goto_if_no_item_space ITEM_RARE_CANDY, 1, _viseu33_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_RARE_CANDY_FROM_FAN_CLUB_CHAIRMAN
_viseu33_ja:
	npc_msg 35
	wait_button
	closemsg
	releaseall
	end
_viseu33_cheio:
	npc_msg 36
	wait_button
	closemsg
	releaseall
	end
scr_viseu_34:
	simple_npc_msg 37
	end
scr_viseu_35:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_KINGS_ROCK_FROM_SLOWPOKE_WELL_MAN, _viseu35_ja
	npc_msg 38
	goto_if_no_item_space ITEM_SOFT_SAND, 1, _viseu35_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_KINGS_ROCK_FROM_SLOWPOKE_WELL_MAN
_viseu35_ja:
	npc_msg 39
	wait_button
	closemsg
	releaseall
	end
_viseu35_cheio:
	npc_msg 40
	wait_button
	closemsg
	releaseall
	end
scr_viseu_36:
	simple_npc_msg 41
	end
scr_viseu_37:
	simple_npc_msg 42
	end
scr_viseu_38:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_BRIGHTPOWDER_FROM_MARY, _viseu38_ja
	npc_msg 43
	goto_if_no_item_space ITEM_BRIGHT_POWDER, 1, _viseu38_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_BRIGHTPOWDER_FROM_MARY
_viseu38_ja:
	npc_msg 44
	wait_button
	closemsg
	releaseall
	end
_viseu38_cheio:
	npc_msg 45
	wait_button
	closemsg
	releaseall
	end
scr_viseu_39:
	simple_npc_msg 46
	end
scr_viseu_40:
	simple_npc_msg 47
	end
scr_viseu_41:
	simple_npc_msg 48
	end
scr_viseu_42:
	simple_npc_msg 49
	end
scr_viseu_43:
	simple_npc_msg 50
	end
scr_viseu_44:
	simple_npc_msg 51
	end
scr_viseu_45:
	simple_npc_msg 52
	end
	.balign 4
