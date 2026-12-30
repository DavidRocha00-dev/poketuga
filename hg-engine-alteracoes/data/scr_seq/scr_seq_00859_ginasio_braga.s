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

// Ginasio de Braga (ficheiro 859). Textos: arquivo 558. A lider usa o treinador 20 e o primeiro cracha.
.data

scrdef scr_gin_lider
scrdef scr_gin_placa
scrdef scr_gin_guia
scrdef_end

scr_gin_lider:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_ZEPHYR, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin_ja
	npc_msg 0
	closemsg
	trainer_battle 20, 0, 0, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _gin_perdeu
	give_badge BADGE_ZEPHYR
	add_special_game_stat 22
	settrainerflag 29
	settrainerflag 50
	npc_msg 1
	buffer_players_name 0
	npc_msg 2
	play_fanfare SEQ_ME_BADGE
	wait_fanfare
	npc_msg 3
	goto _gin_tm
_gin_ja:
	goto_if_set FLAG_GOT_TM51_FROM_FALKNER, _gin_depois
_gin_tm:
	goto_if_no_item_space ITEM_TM009, 1, _gin_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_TM51_FROM_FALKNER
	npc_msg 4
	goto _gin_fim
_gin_depois:
	npc_msg 5
	goto _gin_fim
_gin_cheio:
	npc_msg 10
_gin_fim:
	wait_button
	closemsg
	releaseall
	end
_gin_perdeu:
	white_out
	releaseall
	end

scr_gin_placa:
	play_se SEQ_SE_DP_SELECT
	lockall
	check_badge BADGE_ZEPHYR, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin_placa_nome
	npc_msg 8
	goto _gin_fim
_gin_placa_nome:
	buffer_players_name 0
	npc_msg 9
	goto _gin_fim

scr_gin_guia:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_ZEPHYR, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _gin_guia_depois
	npc_msg 6
	goto _gin_fim
_gin_guia_depois:
	npc_msg 7
	goto _gin_fim
	.balign 4
