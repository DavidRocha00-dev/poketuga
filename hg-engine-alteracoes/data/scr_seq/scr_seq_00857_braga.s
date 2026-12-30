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

// Braga (antiga Violet, ficheiro 857). Textos: arquivo 556 (texto/braga_texto.py).
.data

scrdef scr_br_1
scrdef scr_br_2
scrdef scr_br_3
scrdef scr_br_4
scrdef scr_br_5
scrdef scr_br_6
scrdef scr_br_7
scrdef scr_br_8
scrdef scr_br_9
scrdef scr_br_10
scrdef scr_br_11
scrdef scr_br_12
scrdef scr_br_13
scrdef scr_br_14
scrdef scr_br_15
scrdef scr_br_16
scrdef scr_br_17
scrdef scr_br_18
scrdef scr_br_19
scrdef scr_br_20
scrdef scr_br_21
scrdef scr_br_22
scrdef scr_br_23
scrdef scr_br_24
scrdef scr_br_25
scrdef scr_br_26
scrdef scr_br_27
scrdef scr_br_28
scrdef scr_br_29
scrdef scr_br_30
scrdef scr_br_31
scrdef scr_br_32
scrdef scr_br_33
scrdef scr_br_34
scrdef scr_br_35
scrdef scr_br_36
scrdef scr_br_37
scrdef_end

.macro placa_br msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_br_1:
	placa_br 1
scr_br_2:
	placa_br 2
scr_br_3:
	placa_br 3
scr_br_4:
	placa_br 4
scr_br_5:
	placa_br 5
scr_br_6:
	placa_br 6
scr_br_10:
	simple_npc_msg 10
	end
scr_br_11:
	simple_npc_msg 11
	end
scr_br_12:
	simple_npc_msg 12
	end
scr_br_13:
	simple_npc_msg 13
	end
scr_br_14:
	simple_npc_msg 14
	end
scr_br_15:
	simple_npc_msg 15
	end
scr_br_16:
	simple_npc_msg 16
	end
scr_br_17:
	simple_npc_msg 17
	end
scr_br_18:
	simple_npc_msg 18
	end
scr_br_19:
	simple_npc_msg 19
	end
scr_br_33:
scr_br_34:
	end
scr_br_35:
	simple_npc_msg 35
	end
scr_br_36:
	simple_npc_msg 36
	end
scr_br_7:
scr_br_8:
scr_br_9:
	end
scr_br_21:
	simple_npc_msg 21
	end
scr_br_22:
	simple_npc_msg 22
	end
scr_br_23:
	simple_npc_msg 23
	end
scr_br_24:
	simple_npc_msg 24
	end
scr_br_25:
	simple_npc_msg 25
	end
scr_br_26:
	simple_npc_msg 26
	end
scr_br_27:
	simple_npc_msg 27
	end
scr_br_28:
	simple_npc_msg 28
	end
scr_br_29:
	simple_npc_msg 29
	end
scr_br_30:
	simple_npc_msg 30
	end

// agente da Rota 3: olha para o cracha
scr_br_20:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	check_badge BADGE_ZEPHYR, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _br_tem_cracha
	npc_msg 20
	goto _br_fim
_br_tem_cracha:
	npc_msg 34
_br_fim:
	wait_button
	closemsg
	releaseall
	end

// 37: passagem para a Rota 3. Sem o cracha, o agente manda voltar para tras; com ele, a cena desliga-se.
scr_br_37:
	scrcmd_609
	lockall
	check_badge BADGE_ZEPHYR, VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _br_passa
	npc_msg 20
	closemsg
	apply_movement obj_player, _br_recua
	wait_movement
	releaseall
	end
_br_passa:
	setvar VAR_UNK_40F0, 1
	releaseall
	end
	.balign 4
_br_recua:
	step 14, 1
	step_end
	.balign 4

// elevador: 31 sobe, 32 desce
.macro elevador msg, xx, yy, vira
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg \msg
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _br_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	warp MAP_T22, 0, \xx, \yy, \vira
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	releaseall
	end
.endm
scr_br_31:
	elevador 31, 665, 115, 2
scr_br_32:
	elevador 32, 667, 137, 1
_br_nao:
	npc_msg 33
	wait_button
	closemsg
	releaseall
	end
	.balign 4
