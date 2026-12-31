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

// Rota 7: placas, gente, casa do barqueiro e casa de passagem (ficheiro 252; textos: arquivo 399). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota7_1
scrdef scr_rota7_2
scrdef scr_rota7_3
scrdef scr_rota7_4
scrdef scr_rota7_5
scrdef scr_rota7_6
scrdef scr_rota7_7
scrdef scr_rota7_8
scrdef scr_rota7_9
scrdef scr_rota7_10
scrdef scr_rota7_11
scrdef scr_rota7_12
scrdef scr_rota7_13
scrdef scr_rota7_14
scrdef scr_rota7_15
scrdef scr_rota7_16
scrdef_end

.macro placa_rota7 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota7_1:
	placa_rota7 0
scr_rota7_2:
	placa_rota7 1
scr_rota7_3:
	placa_rota7 2
scr_rota7_4:
	placa_rota7 3
scr_rota7_5:
	placa_rota7 4
scr_rota7_6:
	placa_rota7 5
scr_rota7_7:
	placa_rota7 6
scr_rota7_8:
	simple_npc_msg 7
	end
scr_rota7_9:
	simple_npc_msg 8
	end
scr_rota7_10:
	simple_npc_msg 9
	end
scr_rota7_11:
	simple_npc_msg 10
	end
scr_rota7_12:
	simple_npc_msg 11
	end
scr_rota7_13:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 12
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota713_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 13
	wait_button
	closemsg
	releaseall
	end
_rota713_nao:
	npc_msg 14
	wait_button
	closemsg
	releaseall
	end
scr_rota7_14:
	simple_npc_msg 15
	end
scr_rota7_15:
	simple_npc_msg 16
	end
scr_rota7_16:
	lockall
	npc_msg 17
	wait_button
	closemsg
	setflag FLAG_GOT_MAGNET_FROM_SUNNY
	setvar VAR_UNK_40F1, 1
	releaseall
	end
	.balign 4
