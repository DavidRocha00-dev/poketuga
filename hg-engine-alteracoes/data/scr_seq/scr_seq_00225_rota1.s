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

// Rota 1 (antiga Rota 29, ficheiro de guioes 225). Escrito de raiz. Textos: arquivo 373 (texto/rota1_texto.py).
.data

scrdef scr_r1_ao_entrar      // 1 corre ao carregar o mapa
scrdef scr_r1_amigo          // 2 primeira vez na rota: ensina a apanhar Pokemon e da 5 Poke Balls
scrdef scr_r1_pescador       // 3
scrdef scr_r1_placa_sul      // 4
scrdef scr_r1_placa_norte    // 5
scrdef scr_r1_placa_quinta   // 6
scrdef scr_r1_lavrador       // 7
scrdef scr_r1_alminhas       // 8
scrdef scr_r1_cruzeiro       // 9
scrdef scr_r1_espigueiro     // 10
scrdef_end

.equ AMIGO, 0
.equ MARILL, 1

.macro placa_r1 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_r1_ao_entrar:
	get_friend_sprite VAR_OBJ_1
	end

scr_r1_amigo:
	scrcmd_609
	lockall
	clearflag FLAG_HIDE_ROUTE_29_FRIEND
	clearflag FLAG_HIDE_ROUTE_29_MARILL
	show_person AMIGO
	show_person MARILL
	move_person_facing AMIGO, 694, 0, 356, DIR_SOUTH          // fora do ecra, no caminho: vem a correr de la
	move_person_facing MARILL, 693, 0, 356, DIR_SOUTH
	callstd std_play_friend_music
	apply_movement obj_player, mov_repara
	wait_movement
	apply_movement AMIGO, mov_vem
	apply_movement MARILL, mov_vem
	apply_movement obj_player, mov_vira_norte
	wait_movement
	buffer_players_name 0
	gender_msgbox 0, 1
	closemsg
	apply_movement AMIGO, mov_aproxima
	apply_movement MARILL, mov_aproxima
	wait_movement
	gender_msgbox 2, 3
	closemsg
	catching_tutorial
	gender_msgbox 4, 5
	giveitem_no_check ITEM_POKE_BALL, 5
	gender_msgbox 6, 7
	closemsg
	apply_movement AMIGO, mov_vai
	apply_movement MARILL, mov_vai
	wait_movement
	hide_person AMIGO
	hide_person MARILL
	setflag FLAG_HIDE_ROUTE_29_FRIEND
	setflag FLAG_HIDE_ROUTE_29_MARILL
	setvar VAR_UNK_408B, 2
	callstd std_fade_end_friend_music
	releaseall
	end

scr_r1_pescador:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_OLD_ROD, r1_pescador_ja
	npc_msg 8
	goto_if_no_item_space ITEM_OLD_ROD, 1, r1_pescador_ja
	callstd std_give_item_verbose
	setflag FLAG_GOT_OLD_ROD
r1_pescador_ja:
	npc_msg 9
	wait_button
	closemsg
	releaseall
	end

scr_r1_placa_sul:
	placa_r1 10
scr_r1_placa_norte:
	placa_r1 11
scr_r1_placa_quinta:
	placa_r1 12
scr_r1_lavrador:
	simple_npc_msg 13
	end
scr_r1_alminhas:
	simple_npc_msg 14
	end
scr_r1_cruzeiro:
	simple_npc_msg 15
	end
scr_r1_espigueiro:
	simple_npc_msg 16
	end

	.balign 4
mov_repara:
	step 75, 1
	step 63, 1
	step_end
	.balign 4
mov_vira_norte:
	step 0, 1
	step_end
	.balign 4
mov_vem:
	step 17, 7
	step 3, 1
	step_end
	.balign 4
mov_aproxima:
	step 1, 1
	step_end
	.balign 4
mov_vai:
	step 16, 8
	step_end
	.balign 4
