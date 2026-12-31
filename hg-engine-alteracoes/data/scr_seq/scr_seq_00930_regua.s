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

// Peso da Regua: rua, casas e casas de passagem (ficheiro 930; textos: arquivo 620). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_regua_1
scrdef scr_regua_2
scrdef scr_regua_3
scrdef scr_regua_4
scrdef scr_regua_5
scrdef scr_regua_6
scrdef scr_regua_7
scrdef scr_regua_8
scrdef scr_regua_9
scrdef scr_regua_10
scrdef scr_regua_11
scrdef scr_regua_12
scrdef scr_regua_13
scrdef scr_regua_14
scrdef scr_regua_15
scrdef scr_regua_16
scrdef scr_regua_17
scrdef scr_regua_18
scrdef scr_regua_19
scrdef scr_regua_20
scrdef scr_regua_21
scrdef scr_regua_22
scrdef scr_regua_23
scrdef scr_regua_24
scrdef scr_regua_25
scrdef scr_regua_26
scrdef scr_regua_27
scrdef scr_regua_28
scrdef scr_regua_29
scrdef scr_regua_30
scrdef scr_regua_31
scrdef_end

.macro placa_regua msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_regua_1:
	placa_regua 0
scr_regua_2:
	placa_regua 1
scr_regua_3:
	placa_regua 2
scr_regua_4:
	placa_regua 3
scr_regua_5:
	placa_regua 4
scr_regua_6:
	placa_regua 5
scr_regua_7:
	placa_regua 6
scr_regua_8:
	placa_regua 7
scr_regua_9:
	placa_regua 8
scr_regua_10:
	simple_npc_msg 9
	end
scr_regua_11:
	simple_npc_msg 10
	end
scr_regua_12:
	simple_npc_msg 11
	end
scr_regua_13:
	simple_npc_msg 12
	end
scr_regua_14:
	simple_npc_msg 13
	end
scr_regua_15:
	simple_npc_msg 14
	end
scr_regua_16:
	simple_npc_msg 15
	end
scr_regua_17:
	simple_npc_msg 16
	end
scr_regua_18:
	simple_npc_msg 17
	end
scr_regua_19:
	simple_npc_msg 18
	end
scr_regua_20:
	simple_npc_msg 19
	end
scr_regua_21:
	simple_npc_msg 20
	end
scr_regua_22:
	simple_npc_msg 21
	end
scr_regua_23:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_POISON_BARB_FROM_FRIEDA, _regua23_ja
	npc_msg 22
	goto_if_no_item_space ITEM_ROSE_INCENSE, 1, _regua23_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_POISON_BARB_FROM_FRIEDA
_regua23_ja:
	npc_msg 23
	wait_button
	closemsg
	releaseall
	end
_regua23_cheio:
	npc_msg 24
	wait_button
	closemsg
	releaseall
	end
scr_regua_24:
	simple_npc_msg 25
	end
scr_regua_25:
	simple_npc_msg 26
	end
scr_regua_26:
	simple_npc_msg 27
	end
scr_regua_27:
	simple_npc_msg 28
	end
scr_regua_28:
	simple_npc_msg 29
	end
scr_regua_29:
	simple_npc_msg 30
	end
scr_regua_30:
	simple_npc_msg 31
	end
scr_regua_31:
	simple_npc_msg 32
	end
	.balign 4
