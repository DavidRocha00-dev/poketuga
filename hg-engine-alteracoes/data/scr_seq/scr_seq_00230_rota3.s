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

// Rota 3 (antiga Route 31, ficheiro 230): rua, duas casas de passagem, Casa do Penedo e abrigo. Textos: arquivo 378 (texto/rota3_texto.py).
.data

scrdef scr_r3_1
scrdef scr_r3_2
scrdef scr_r3_3
scrdef scr_r3_4
scrdef scr_r3_5
scrdef scr_r3_6
scrdef scr_r3_7
scrdef scr_r3_8
scrdef scr_r3_9
scrdef scr_r3_10
scrdef scr_r3_11
scrdef scr_r3_12
scrdef scr_r3_13
scrdef scr_r3_14
scrdef scr_r3_15
scrdef scr_r3_16
scrdef scr_r3_17
scrdef scr_r3_18
scrdef_end

.macro placa_r3 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_r3_1:
	placa_r3 1
scr_r3_2:
	placa_r3 2
scr_r3_3:
	placa_r3 3
scr_r3_4:
	placa_r3 4
scr_r3_5:
	placa_r3 5
scr_r3_6:
	placa_r3 6
scr_r3_7:
	placa_r3 7
scr_r3_8:
	simple_npc_msg 8
	end
scr_r3_9:
	simple_npc_msg 9
	end
scr_r3_10:
	simple_npc_msg 10
	end
scr_r3_11:
	simple_npc_msg 11
	end
scr_r3_12:
	simple_npc_msg 12
	end
scr_r3_13:
	simple_npc_msg 13
	end
scr_r3_14:
	simple_npc_msg 14
	end
scr_r3_15:
	simple_npc_msg 15
	end
scr_r3_16:
	simple_npc_msg 16
	end
scr_r3_17:
	simple_npc_msg 17
	end

// abrigo do pastor: cura a equipa a quem quiser
scr_r3_18:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 18
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _r3_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 19
	goto _r3_fim
_r3_nao:
	npc_msg 20
_r3_fim:
	wait_button
	closemsg
	releaseall
	end
	.balign 4
