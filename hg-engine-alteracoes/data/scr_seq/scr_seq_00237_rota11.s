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

// Rota 11: estrada, queijaria e casa de passagem da Guarda (ficheiro 237; textos: arquivo 384). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota11_1
scrdef scr_rota11_2
scrdef scr_rota11_3
scrdef scr_rota11_4
scrdef scr_rota11_5
scrdef scr_rota11_6
scrdef scr_rota11_7
scrdef scr_rota11_8
scrdef scr_rota11_9
scrdef scr_rota11_10
scrdef scr_rota11_11
scrdef scr_rota11_12
scrdef scr_rota11_13
scrdef scr_rota11_14
scrdef scr_rota11_15
scrdef scr_rota11_16
scrdef scr_rota11_17
scrdef scr_rota11_18
scrdef scr_rota11_19
scrdef scr_rota11_20
scrdef scr_rota11_21
scrdef_end

.macro placa_rota11 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota11_1:
	placa_rota11 0
scr_rota11_2:
	placa_rota11 1
scr_rota11_3:
	placa_rota11 2
scr_rota11_4:
	placa_rota11 3
scr_rota11_5:
	placa_rota11 4
scr_rota11_6:
	placa_rota11 5
scr_rota11_7:
	placa_rota11 6
scr_rota11_8:
	simple_npc_msg 7
	end
scr_rota11_9:
	simple_npc_msg 8
	end
scr_rota11_10:
	simple_npc_msg 9
	end
scr_rota11_11:
	simple_npc_msg 10
	end
scr_rota11_12:
	simple_npc_msg 11
	end
scr_rota11_13:
	simple_npc_msg 12
	end
scr_rota11_14:
	simple_npc_msg 13
	end
scr_rota11_15:
	simple_npc_msg 14
	end
scr_rota11_16:
	simple_npc_msg 15
	end
scr_rota11_17:
	simple_npc_msg 16
	end
scr_rota11_18:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 17
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota1118_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 18
	wait_button
	closemsg
	releaseall
	end
_rota1118_nao:
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
scr_rota11_19:
	simple_npc_msg 20
	end
scr_rota11_20:
	simple_npc_msg 21
	end
scr_rota11_21:
	simple_npc_msg 22
	end
	.balign 4
