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

// Hidden grottos: um guiao por Pokemon (ficheiro 92; textos: arquivo 353). Feito por mapa/guiao.py: nao mexer a mao.
.data

scrdef scr_clareira_1
scrdef scr_clareira_2
scrdef scr_clareira_3
scrdef scr_clareira_4
scrdef scr_clareira_5
scrdef scr_clareira_6
scrdef scr_clareira_7
scrdef scr_clareira_8
scrdef scr_clareira_9
scrdef_end

.macro placa_clareira msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_clareira_1:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 0
	play_cry SPECIES_THWACKEY, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_THWACKEY, 5, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TM05_FROM_ROUTE_32_MAN
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira1_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira1_foi
	setflag FLAG_GOT_TM84_FROM_JANINE
_clareira1_foi:
	hide_person 0
	releaseall
	end
_clareira1_perdeu:
	white_out
	releaseall
	end
scr_clareira_2:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 1
	play_cry SPECIES_DRIZZILE, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_DRIZZILE, 15, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TM89_FROM_BUGSY
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira2_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira2_foi
	setflag FLAG_GOT_TM29_FROM_MR_PSYCHIC
_clareira2_foi:
	hide_person 1
	releaseall
	end
_clareira2_perdeu:
	white_out
	releaseall
	end
scr_clareira_3:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 2
	play_cry SPECIES_PANCHAM, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_PANCHAM, 15, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TM45_FROM_WHITNEY
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira3_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira3_foi
	setflag FLAG_GOT_SACRED_ASH_FROM_ROUTE_2_LAB_AIDE
_clareira3_foi:
	hide_person 2
	releaseall
	end
_clareira3_perdeu:
	white_out
	releaseall
	end
scr_clareira_4:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 3
	play_cry SPECIES_GREEDENT, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_GREEDENT, 20, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TM83_FROM_MOOMOO_FARM_WOMAN
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira4_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira4_foi
	setflag FLAG_GOT_TM47_FROM_ROUTE_28_CELEBRITY
_clareira4_foi:
	hide_person 3
	releaseall
	end
_clareira4_perdeu:
	white_out
	releaseall
	end
scr_clareira_5:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 4
	play_cry SPECIES_SPRITZEE, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_SPRITZEE, 16, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_LOAN_SHUCKLE
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira5_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira5_foi
	setflag FLAG_GOT_MAREEP_EGG_FROM_PRIMO
_clareira5_foi:
	hide_person 4
	releaseall
	end
_clareira5_perdeu:
	white_out
	releaseall
	end
scr_clareira_6:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 5
	play_cry SPECIES_MUDBRAY, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_MUDBRAY, 18, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TM59_FROM_CLAIR
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira6_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira6_foi
	setflag FLAG_GOT_WOOPER_EGG_FROM_PRIMO
_clareira6_foi:
	hide_person 5
	releaseall
	end
_clareira6_perdeu:
	white_out
	releaseall
	end
scr_clareira_7:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 6
	play_cry SPECIES_BINACLE, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_BINACLE, 20, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_PP_MAX_FROM_VERMILLION_CITY_MAN
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira7_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira7_foi
	setflag FLAG_GOT_SLUGMA_EGG_FROM_PRIMO
_clareira7_foi:
	hide_person 6
	releaseall
	end
_clareira7_perdeu:
	white_out
	releaseall
	end
scr_clareira_8:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 7
	play_cry SPECIES_CLAUNCHER, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_CLAUNCHER, 25, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_TYROGUE_FROM_KARATE_KING
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira8_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira8_foi
	setflag FLAG_GOT_RAGECANDYBAR
_clareira8_foi:
	hide_person 7
	releaseall
	end
_clareira8_perdeu:
	white_out
	releaseall
	end
scr_clareira_9:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 8
	play_cry SPECIES_NOIVERN, 0
	wait_cry
	closemsg
	setflag FLAG_ENGAGING_STATIC_POKEMON
	wild_battle SPECIES_NOIVERN, 20, 0
	clearflag FLAG_ENGAGING_STATIC_POKEMON
	setflag FLAG_GOT_POWER_PLANT_MANAGERS_STORY
	check_battle_won VAR_SPECIAL_RESULT
	compare VAR_SPECIAL_RESULT, 0
	goto_if_eq _clareira9_perdeu
	get_static_encounter_outcome VAR_TEMP_x4001
	compare VAR_TEMP_x4001, 4
	goto_if_ne _clareira9_foi
	setflag FLAG_GOT_LURE_BALL_FROM_ROUTE_32_KURT_FAN
_clareira9_foi:
	hide_person 8
	releaseall
	end
_clareira9_perdeu:
	white_out
	releaseall
	end
	.balign 4
