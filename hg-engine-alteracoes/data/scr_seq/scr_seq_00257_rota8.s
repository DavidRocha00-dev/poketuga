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

// Rota 8: placas, gente, casas e casa de passagem (ficheiro 257; textos: arquivo 404). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota8_1
scrdef scr_rota8_2
scrdef scr_rota8_3
scrdef scr_rota8_4
scrdef scr_rota8_5
scrdef scr_rota8_6
scrdef scr_rota8_7
scrdef scr_rota8_8
scrdef scr_rota8_9
scrdef scr_rota8_10
scrdef scr_rota8_11
scrdef scr_rota8_12
scrdef scr_rota8_13
scrdef scr_rota8_14
scrdef scr_rota8_15
scrdef scr_rota8_16
scrdef_end

.macro placa_rota8 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota8_1:
	placa_rota8 0
scr_rota8_2:
	placa_rota8 1
scr_rota8_3:
	placa_rota8 2
scr_rota8_4:
	placa_rota8 3
scr_rota8_5:
	placa_rota8 4
scr_rota8_6:
	placa_rota8 5
scr_rota8_7:
	placa_rota8 6
scr_rota8_8:
	simple_npc_msg 7
	end
scr_rota8_9:
	simple_npc_msg 8
	end
scr_rota8_10:
	simple_npc_msg 9
	end
scr_rota8_11:
	simple_npc_msg 10
	end
scr_rota8_12:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_unset 2522, _rota812_segue
	goto_if_set 2523, _rota812_segue
	npc_msg 20
	goto_if_no_item_space ITEM_RED_CHAIN, 1, _rota812_cheio
	callstd std_give_item_verbose
	setflag 2523
	npc_msg 21
	wait_button
	closemsg
	releaseall
	end
_rota812_segue:
	goto_if_set FLAG_GOT_SHARP_BEAK_FROM_MONICA, _rota812_ja
	npc_msg 11
	goto_if_no_item_space ITEM_AMULET_COIN, 1, _rota812_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_SHARP_BEAK_FROM_MONICA
_rota812_ja:
	npc_msg 12
	wait_button
	closemsg
	releaseall
	end
_rota812_cheio:
	npc_msg 13
	wait_button
	closemsg
	releaseall
	end
scr_rota8_13:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 14
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota813_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 15
	wait_button
	closemsg
	releaseall
	end
_rota813_nao:
	npc_msg 16
	wait_button
	closemsg
	releaseall
	end
scr_rota8_14:
	simple_npc_msg 17
	end
scr_rota8_15:
	simple_npc_msg 18
	end
scr_rota8_16:
	simple_npc_msg 19
	end
	.balign 4
