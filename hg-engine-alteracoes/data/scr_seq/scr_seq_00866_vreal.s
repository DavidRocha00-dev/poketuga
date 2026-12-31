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

// Vila Real (antiga Azalea, ficheiro 866): rua, casa de passagem para a Rota 4 e a da Rota 3. Textos: arquivo 564 (texto/vreal_texto.py).
.data

scrdef scr_vr_1
scrdef scr_vr_2
scrdef scr_vr_3
scrdef scr_vr_4
scrdef scr_vr_5
scrdef scr_vr_6
scrdef scr_vr_7
scrdef scr_vr_8
scrdef scr_vr_9
scrdef scr_vr_10
scrdef scr_vr_11
scrdef scr_vr_12
scrdef scr_vr_13
scrdef scr_vr_14
scrdef scr_vr_15
scrdef scr_vr_16
scrdef scr_vr_17
scrdef scr_vr_18
scrdef scr_vr_19
scrdef scr_vr_20
scrdef scr_vr_21
scrdef scr_vr_22
scrdef scr_vr_23
scrdef scr_vr_24
scrdef scr_vr_25
scrdef scr_vr_26
scrdef scr_vr_27
scrdef scr_vr_28
scrdef scr_vr_29
scrdef scr_vr_30
scrdef scr_vr_31
scrdef scr_vr_32
scrdef_end

.macro placa_scr_vr msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_vr_1:
	placa_scr_vr 1
scr_vr_2:
	placa_scr_vr 2
scr_vr_3:
	placa_scr_vr 3
scr_vr_4:
	placa_scr_vr 4
scr_vr_5:
	placa_scr_vr 5
scr_vr_6:
	placa_scr_vr 6
scr_vr_7:
	end
scr_vr_8:
	end
scr_vr_9:
	end
scr_vr_10:
	simple_npc_msg 10
	end
scr_vr_11:
	simple_npc_msg 11
	end
scr_vr_12:
	simple_npc_msg 12
	end
scr_vr_13:
	simple_npc_msg 13
	end
scr_vr_14:
	simple_npc_msg 14
	end
scr_vr_15:
	simple_npc_msg 15
	end
scr_vr_16:
	simple_npc_msg 16
	end
scr_vr_17:
	simple_npc_msg 17
	end
scr_vr_18:
	simple_npc_msg 18
	end
scr_vr_19:
	simple_npc_msg 19
	end
scr_vr_20:
	simple_npc_msg 20
	end
scr_vr_21:
	simple_npc_msg 21
	end
scr_vr_22:
	simple_npc_msg 22
	end
scr_vr_23:
	simple_npc_msg 23
	end
scr_vr_24:
	simple_npc_msg 24
	end
scr_vr_25:
	simple_npc_msg 25
	end
scr_vr_26:
	simple_npc_msg 26
	end
scr_vr_27:
	simple_npc_msg 27
	end
scr_vr_28:
	simple_npc_msg 28
	end
scr_vr_29:
	simple_npc_msg 29
	end
scr_vr_30:
	simple_npc_msg 30
	end
scr_vr_31:
	simple_npc_msg 31
	end
scr_vr_32:
	simple_npc_msg 32
	end
	.balign 4
