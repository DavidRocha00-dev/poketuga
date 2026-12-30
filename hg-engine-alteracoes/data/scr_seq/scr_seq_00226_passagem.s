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

// Casas de passagem da Rota 1 (ficheiro 226, usado pelas duas). Textos: arquivo 374.
.data

scrdef scr_pass_vazio
scrdef scr_pass_balcao
scrdef scr_pass_rapaz
scrdef scr_pass_senhora
scrdef_end

scr_pass_vazio:
	end
scr_pass_balcao:
	simple_npc_msg 0
	end
scr_pass_rapaz:
	simple_npc_msg 1
	end
scr_pass_senhora:
	simple_npc_msg 2
	end
	.balign 4
