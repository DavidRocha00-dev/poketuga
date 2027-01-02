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

// Rota 9: estrada, praia e casas (ficheiro 232; textos: arquivo 380). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_rota9_1
scrdef scr_rota9_2
scrdef scr_rota9_3
scrdef scr_rota9_4
scrdef scr_rota9_5
scrdef scr_rota9_6
scrdef scr_rota9_7
scrdef scr_rota9_8
scrdef scr_rota9_9
scrdef scr_rota9_10
scrdef scr_rota9_11
scrdef scr_rota9_12
scrdef scr_rota9_13
scrdef scr_rota9_14
scrdef scr_rota9_15
scrdef scr_rota9_16
scrdef scr_rota9_17
scrdef scr_rota9_18
scrdef_end

.macro placa_rota9 msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_rota9_1:
	placa_rota9 0
scr_rota9_2:
	placa_rota9 1
scr_rota9_3:
	placa_rota9 2
scr_rota9_4:
	placa_rota9 3
scr_rota9_5:
	placa_rota9 4
scr_rota9_6:
	placa_rota9 5
scr_rota9_7:
	placa_rota9 6
scr_rota9_8:
	simple_npc_msg 7
	end
scr_rota9_9:
	simple_npc_msg 8
	end
scr_rota9_10:
	simple_npc_msg 9
	end
scr_rota9_11:
	simple_npc_msg 10
	end
scr_rota9_12:
	simple_npc_msg 11
	end
scr_rota9_13:
	simple_npc_msg 12
	end
scr_rota9_14:
	simple_npc_msg 13
	end
scr_rota9_15:
	simple_npc_msg 14
	end
scr_rota9_16:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 15
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota916_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	play_fanfare SEQ_ME_ASA
	wait_fanfare
	heal_party
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	npc_msg 16
	wait_button
	closemsg
	releaseall
	end
_rota916_nao:
	npc_msg 17
	wait_button
	closemsg
	releaseall
	end
scr_rota9_17:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_TRADE_OLIVINE_CITY_KRABBY_VOLTORB, _rota917_ja
	npc_msg 18
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota917_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	scrcmd_566
	get_party_selection VAR_SPECIAL_RESULT
	restore_overworld
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	compare VAR_SPECIAL_RESULT, 255
	goto_if_eq _rota917_nao
	load_npc_trade 2
	copyvar VAR_SPECIAL_x8004, VAR_SPECIAL_RESULT
	get_partymon_species VAR_SPECIAL_x8004, VAR_SPECIAL_x8005
	npc_trade_get_req_species VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_x8005, VAR_SPECIAL_RESULT
	goto_if_ne _rota917_outro
	npc_trade_exec VAR_SPECIAL_x8004
	npc_trade_end
	setflag FLAG_TRADE_OLIVINE_CITY_KRABBY_VOLTORB
	npc_msg 19
	wait_button
	closemsg
	releaseall
	end
_rota917_outro:
	npc_trade_end
	npc_msg 20
	wait_button
	closemsg
	releaseall
	end
_rota917_nao:
	npc_msg 21
	wait_button
	closemsg
	releaseall
	end
_rota917_ja:
	npc_msg 22
	wait_button
	closemsg
	releaseall
	end
scr_rota9_18:
	play_se SEQ_SE_DP_SELECT
	lockall
	npc_msg 23
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota918_nao
	closemsg
	play_se SEQ_SE_GS_KI_UGOKU
	wait 30, VAR_SPECIAL_RESULT
	random VAR_SPECIAL_RESULT, 4
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _rota918_nada
	play_cry SPECIES_HELIOPTILE, 0
	wait_cry
	wild_battle SPECIES_HELIOPTILE, 23, 0
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _rota918_perdeu
	releaseall
	end
_rota918_perdeu:
	white_out
	releaseall
	end
_rota918_nao:
	closemsg
	releaseall
	end
_rota918_nada:
	npc_msg 24
	wait_button
	closemsg
	releaseall
	end
_rota918_cedo:
	npc_msg 25
	wait_button
	closemsg
	releaseall
	end
	.balign 4
