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

// Quinta do Tamega (antiga casa da Rota 30, ficheiro 228): a dona cura a equipa uma vez por dia. Textos: arquivo 376.
.data

scrdef scr_quinta_dona
scrdef_end

scr_quinta_dona:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_DAILY_GOT_SHOCK_RIBBON, quinta_ja
	npc_msg 0
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	setflag FLAG_DAILY_GOT_SHOCK_RIBBON
	npc_msg 1
	wait_button
	closemsg
	releaseall
	end
quinta_ja:
	npc_msg 2
	wait_button
	closemsg
	releaseall
	end
	.balign 4
