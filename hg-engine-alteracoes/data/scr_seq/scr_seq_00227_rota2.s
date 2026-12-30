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

// Rota 2 (antiga Route 30, ficheiro 227). Textos: arquivo 375 (texto/rota2_texto.py).
.data

scrdef scr_r2_vazio
scrdef scr_r2_vazio
scrdef scr_r2_ponte
scrdef scr_r2_placa_sul
scrdef scr_r2_placa_norte
scrdef scr_r2_placa_termas
scrdef scr_r2_placa_citania
scrdef scr_r2_casa_redonda
scrdef scr_r2_tanque
scrdef_end

.macro placa_r2 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_r2_vazio:
	end
scr_r2_ponte:
	simple_npc_msg 2
	end
scr_r2_placa_sul:
	placa_r2 3
scr_r2_placa_norte:
	placa_r2 4
scr_r2_placa_termas:
	placa_r2 5
scr_r2_placa_citania:
	placa_r2 6
scr_r2_casa_redonda:
	simple_npc_msg 7
	end
scr_r2_tanque:
	simple_npc_msg 8
	end
	.balign 4
