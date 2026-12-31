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

// Rota 5: placas, gente, casas (ficheiro 247; textos: arquivo 394). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota5_1
scrdef scr_rota5_2
scrdef scr_rota5_3
scrdef scr_rota5_4
scrdef scr_rota5_5
scrdef scr_rota5_6
scrdef scr_rota5_7
scrdef scr_rota5_8
scrdef scr_rota5_9
scrdef scr_rota5_10
scrdef scr_rota5_11
scrdef scr_rota5_12
scrdef scr_rota5_13
scrdef scr_rota5_14
scrdef scr_rota5_15
scrdef scr_rota5_16
scrdef_end

.macro placa_rota5 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota5_1:
	placa_rota5 0
scr_rota5_2:
	placa_rota5 1
scr_rota5_3:
	placa_rota5 2
scr_rota5_4:
	placa_rota5 3
scr_rota5_5:
	placa_rota5 4
scr_rota5_6:
	placa_rota5 5
scr_rota5_7:
	placa_rota5 6
scr_rota5_8:
	placa_rota5 7
scr_rota5_9:
	simple_npc_msg 8
	end
scr_rota5_10:
	simple_npc_msg 9
	end
scr_rota5_11:
	simple_npc_msg 10
	end
scr_rota5_12:
	simple_npc_msg 11
	end
scr_rota5_13:
	simple_npc_msg 12
	end
scr_rota5_14:
	simple_npc_msg 13
	end
scr_rota5_15:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_HARD_STONE_FROM_ARTHUR, _rota515_ja
	npc_msg 14
	goto_if_no_item_space ITEM_HARD_STONE, 1, _rota515_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_HARD_STONE_FROM_ARTHUR
_rota515_ja:
	npc_msg 15
	wait_button
	closemsg
	releaseall
	end
_rota515_cheio:
	npc_msg 16
	wait_button
	closemsg
	releaseall
	end
scr_rota5_16:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 17
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota516_nao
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
_rota516_nao:
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
	.balign 4
