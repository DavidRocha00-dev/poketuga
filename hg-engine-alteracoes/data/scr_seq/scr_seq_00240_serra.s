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

// Serra da Estrela: planalto, Torre, vale, gruta e casas (ficheiro 240; textos: arquivo 387). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_serra_1
scrdef scr_serra_2
scrdef scr_serra_3
scrdef scr_serra_4
scrdef scr_serra_5
scrdef scr_serra_6
scrdef scr_serra_7
scrdef scr_serra_8
scrdef scr_serra_9
scrdef scr_serra_10
scrdef scr_serra_11
scrdef scr_serra_12
scrdef scr_serra_13
scrdef scr_serra_14
scrdef scr_serra_15
scrdef scr_serra_16
scrdef scr_serra_17
scrdef scr_serra_18
scrdef scr_serra_19
scrdef scr_serra_20
scrdef scr_serra_21
scrdef scr_serra_22
scrdef scr_serra_23
scrdef scr_serra_24
scrdef scr_serra_25
scrdef scr_serra_26
scrdef scr_serra_27
scrdef scr_serra_28
scrdef scr_serra_29
scrdef scr_serra_30
scrdef scr_serra_31
scrdef scr_serra_32
scrdef scr_serra_33
scrdef scr_serra_34
scrdef scr_serra_35
scrdef scr_serra_36
scrdef scr_serra_37
scrdef scr_serra_38
scrdef scr_serra_39
scrdef scr_serra_40
scrdef_end

.macro placa_serra msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_serra_1:
	placa_serra 0
scr_serra_2:
	placa_serra 1
scr_serra_3:
	placa_serra 2
scr_serra_4:
	placa_serra 3
scr_serra_5:
	placa_serra 4
scr_serra_6:
	placa_serra 5
scr_serra_7:
	placa_serra 6
scr_serra_8:
	placa_serra 7
scr_serra_9:
	placa_serra 8
scr_serra_10:
	placa_serra 9
scr_serra_11:
	placa_serra 10
scr_serra_12:
	placa_serra 11
scr_serra_13:
	placa_serra 12
scr_serra_14:
	simple_npc_msg 13
	end
scr_serra_15:
	simple_npc_msg 14
	end
scr_serra_16:
	simple_npc_msg 15
	end
scr_serra_17:
	simple_npc_msg 16
	end
scr_serra_18:
	simple_npc_msg 17
	end
scr_serra_19:
	simple_npc_msg 18
	end
scr_serra_20:
	simple_npc_msg 19
	end
scr_serra_21:
	simple_npc_msg 20
	end
scr_serra_22:
	simple_npc_msg 21
	end
scr_serra_23:
	simple_npc_msg 22
	end
scr_serra_24:
	simple_npc_msg 23
	end
scr_serra_25:
	simple_npc_msg 24
	end
scr_serra_26:
	simple_npc_msg 25
	end
scr_serra_27:
	simple_npc_msg 26
	end
scr_serra_28:
	simple_npc_msg 27
	end
scr_serra_29:
	simple_npc_msg 28
	end
scr_serra_30:
	simple_npc_msg 29
	end
scr_serra_31:
	simple_npc_msg 30
	end
scr_serra_32:
	simple_npc_msg 31
	end
scr_serra_33:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 32
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _serra33_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 33
	wait_button
	closemsg
	releaseall
	end
_serra33_nao:
	npc_msg 34
	wait_button
	closemsg
	releaseall
	end
scr_serra_34:
	simple_npc_msg 35
	end
scr_serra_35:
	simple_npc_msg 36
	end
scr_serra_36:
	simple_npc_msg 37
	end
scr_serra_37:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_TM85_FROM_VIRIDIAN_CITY_MAN, _serra37_ja
	npc_msg 38
	goto_if_no_item_space ITEM_BLACK_BELT, 1, _serra37_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM85_FROM_VIRIDIAN_CITY_MAN
_serra37_ja:
	npc_msg 39
	wait_button
	closemsg
	releaseall
	end
_serra37_cheio:
	npc_msg 40
	wait_button
	closemsg
	releaseall
	end
scr_serra_38:
	simple_npc_msg 41
	end
scr_serra_39:
	simple_npc_msg 42
	end
scr_serra_40:
	simple_npc_msg 43
	end
	.balign 4
