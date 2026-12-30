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

// Gente das seis casas de Braga (ficheiro 862). Textos: arquivo 560.
.data

scrdef scr_casa_0
scrdef scr_casa_1
scrdef scr_casa_2
scrdef scr_casa_3
scrdef scr_casa_4
scrdef scr_casa_5
scrdef_end

scr_casa_0:
	simple_npc_msg 0
	end
scr_casa_1:
	simple_npc_msg 1
	end
scr_casa_2:
	simple_npc_msg 2
	end
scr_casa_3:
	simple_npc_msg 3
	end
scr_casa_4:
	simple_npc_msg 4
	end
scr_casa_5:
	simple_npc_msg 5
	end
	.balign 4
