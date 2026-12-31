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

// Miranda do Douro: rua, casas e casas de passagem (ficheiro 941; textos: arquivo 629). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_miranda_1
scrdef scr_miranda_2
scrdef scr_miranda_3
scrdef scr_miranda_4
scrdef scr_miranda_5
scrdef scr_miranda_6
scrdef scr_miranda_7
scrdef scr_miranda_8
scrdef scr_miranda_9
scrdef scr_miranda_10
scrdef scr_miranda_11
scrdef scr_miranda_12
scrdef scr_miranda_13
scrdef scr_miranda_14
scrdef scr_miranda_15
scrdef scr_miranda_16
scrdef scr_miranda_17
scrdef scr_miranda_18
scrdef scr_miranda_19
scrdef scr_miranda_20
scrdef scr_miranda_21
scrdef scr_miranda_22
scrdef scr_miranda_23
scrdef scr_miranda_24
scrdef scr_miranda_25
scrdef scr_miranda_26
scrdef scr_miranda_27
scrdef scr_miranda_28
scrdef scr_miranda_29
scrdef_end

.macro placa_miranda msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_miranda_1:
	placa_miranda 0
scr_miranda_2:
	placa_miranda 1
scr_miranda_3:
	placa_miranda 2
scr_miranda_4:
	placa_miranda 3
scr_miranda_5:
	placa_miranda 4
scr_miranda_6:
	placa_miranda 5
scr_miranda_7:
	placa_miranda 6
scr_miranda_8:
	placa_miranda 7
scr_miranda_9:
	simple_npc_msg 8
	end
scr_miranda_10:
	simple_npc_msg 9
	end
scr_miranda_11:
	simple_npc_msg 10
	end
scr_miranda_12:
	simple_npc_msg 11
	end
scr_miranda_13:
	simple_npc_msg 12
	end
scr_miranda_14:
	simple_npc_msg 13
	end
scr_miranda_15:
	simple_npc_msg 14
	end
scr_miranda_16:
	simple_npc_msg 15
	end
scr_miranda_17:
	simple_npc_msg 16
	end
scr_miranda_18:
	simple_npc_msg 17
	end
scr_miranda_19:
	simple_npc_msg 18
	end
scr_miranda_20:
	simple_npc_msg 19
	end
scr_miranda_21:
	simple_npc_msg 20
	end
scr_miranda_22:
	simple_npc_msg 21
	end
scr_miranda_23:
	simple_npc_msg 22
	end
scr_miranda_24:
	simple_npc_msg 23
	end
scr_miranda_25:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_SOFT_SAND_FROM_SANTOS, _miranda25_ja
	npc_msg 24
	goto_if_no_item_space ITEM_SILK_SCARF, 1, _miranda25_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_SOFT_SAND_FROM_SANTOS
_miranda25_ja:
	npc_msg 25
	wait_button
	closemsg
	releaseall
	end
_miranda25_cheio:
	npc_msg 26
	wait_button
	closemsg
	releaseall
	end
scr_miranda_26:
	simple_npc_msg 27
	end
scr_miranda_27:
	simple_npc_msg 28
	end
scr_miranda_28:
	simple_npc_msg 29
	end
scr_miranda_29:
	simple_npc_msg 30
	end
	.balign 4
