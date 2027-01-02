// Guimaraes (antiga Cherrygrove, ficheiro de guioes 850). Escrito de raiz: placas, guardas das saidas e gente da cidade.
// As cenas antigas (guia, rival, fotografo) ficam vazias; os numeros dos guioes antigos mantem-se para os eventos antigos nao rebentarem.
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

// text archive to grab from: 550.txt

.data

scrdef scr_guim_vazio_1          // 1
scrdef scr_guim_vazio_2          // 2
scrdef scr_guim_vazio_3          // 3
scrdef scr_guim_vazio_4          // 4
scrdef scr_guim_pescador         // 5  homem dos tanques de Couros
scrdef scr_guim_muralha          // 6  AQUI NASCEU PORTUGAL
scrdef scr_guim_placa_cidade     // 7
scrdef scr_guim_gente_santiago   // 8
scrdef scr_guim_gente_oliveira   // 9
scrdef scr_guim_vazio_10         // 10
scrdef scr_guim_ao_entrar        // 11 corre ao carregar o mapa
scrdef scr_guim_placa_castelo    // 12
scrdef scr_guim_placa_paco       // 13
scrdef scr_guim_placa_rota2      // 14
scrdef scr_guim_placa_couros     // 15
scrdef scr_guim_estatua          // 16
scrdef scr_guim_padrao           // 17
scrdef scr_guim_oliveira         // 18
scrdef scr_guim_igreja           // 19
scrdef scr_guim_capela           // 20
scrdef scr_guim_guarda_braga     // 21
scrdef scr_guim_guarda_penha     // 22
scrdef scr_guim_portao           // 23
scrdef scr_guim_placa_penha      // 24
scrdef scr_guim_paco_porta       // 25
scrdef scr_guim_chafariz         // 26
scrdef scr_guim_campo            // 27
scrdef scr_guim_mestre_pau       // 28 mestre do jogo do pau: ensina Branch Poke (nivel 30)
scrdef_end

.macro placa_guim msg
	scrcmd_055 2, 0
	scrcmd_057 3
	scrcmd_058
	trainer_tips \msg, VAR_SPECIAL_RESULT
	callstd std_signpost
	end
.endm

scr_guim_vazio_1:
scr_guim_vazio_2:
scr_guim_vazio_3:
scr_guim_vazio_4:
scr_guim_vazio_10:
	end

scr_guim_ao_entrar:
	setflag FLAG_HIDE_CAMERON
	end

scr_guim_pescador:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	goto_if_set FLAG_GOT_MYSTIC_WATER_FROM_CHERRYGROVE_CITY_MAN, _pescador_ja
	npc_msg 20
	goto_if_no_item_space ITEM_MYSTIC_WATER, 1, _pescador_cheio
	callstd std_give_item_verbose
	setflag FLAG_GOT_MYSTIC_WATER_FROM_CHERRYGROVE_CITY_MAN
_pescador_ja:
	npc_msg 21
	wait_button
	closemsg
	releaseall
	end

_pescador_cheio:
	npc_msg 22
	wait_button
	closemsg
	releaseall
	end

scr_guim_muralha:
	placa_guim 24

scr_guim_placa_cidade:
	direction_signpost 23, 0, 12, VAR_SPECIAL_RESULT
	scrcmd_057 3
	scrcmd_058
	scrcmd_060 VAR_SPECIAL_RESULT
	callstd std_signpost
	end

scr_guim_gente_santiago:
	simple_npc_msg 36
	end

scr_guim_gente_oliveira:
	simple_npc_msg 37
	end

scr_guim_placa_castelo:
	placa_guim 25
scr_guim_placa_paco:
	placa_guim 26
scr_guim_placa_rota2:
	placa_guim 27
scr_guim_placa_couros:
	placa_guim 28
scr_guim_estatua:
	placa_guim 29
scr_guim_padrao:
	placa_guim 30
scr_guim_oliveira:
	placa_guim 31
scr_guim_igreja:
	placa_guim 32
scr_guim_capela:
	placa_guim 33
scr_guim_portao:
	placa_guim 38
scr_guim_placa_penha:
	placa_guim 39
scr_guim_chafariz:
	placa_guim 40
scr_guim_campo:
	placa_guim 41
scr_guim_paco_porta:
	placa_guim 42

scr_guim_guarda_braga:
	simple_npc_msg 34
	end

scr_guim_guarda_penha:
	simple_npc_msg 35
	end

scr_guim_mestre_pau:
	play_se SEQ_SE_DP_SELECT
	lockall
	faceplayer
	npc_msg 43
	touchscreen_menu_hide
	getmenuchoice VAR_SPECIAL_RESULT
	touchscreen_menu_show
	compare VAR_SPECIAL_RESULT, 0
	goto_if_ne _pau_nao
	closemsg
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	scrcmd_566
	get_party_selection VAR_SPECIAL_x8000
	restore_overworld
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	compare VAR_SPECIAL_x8000, 255
	goto_if_eq _pau_nao
	get_partymon_species VAR_SPECIAL_x8000, VAR_SPECIAL_x8001
	compare VAR_SPECIAL_x8001, SPECIES_FLETCHLING
	goto_if_eq _pau_sapo
	compare VAR_SPECIAL_x8001, SPECIES_FLETCHINDER
	goto_if_eq _pau_sapo
	npc_msg 45
	wait_button
	closemsg
	releaseall
	end
_pau_sapo:
	mon_get_level VAR_SPECIAL_RESULT, VAR_SPECIAL_x8000
	compare VAR_SPECIAL_RESULT, 30
	goto_if_lt _pau_verde
	mon_has_move VAR_SPECIAL_RESULT, MOVE_BRANCH_POKE, VAR_SPECIAL_x8000
	compare VAR_SPECIAL_RESULT, 1
	goto_if_eq _pau_sabe
	fade_screen 6, 1, 0, RGB_BLACK
	wait_fade
	move_tutor_init VAR_SPECIAL_x8000, MOVE_BRANCH_POKE
	move_relearner_get_result VAR_SPECIAL_RESULT
	restore_overworld
	fade_screen 6, 1, 1, RGB_BLACK
	wait_fade
	compare VAR_SPECIAL_RESULT, 255
	goto_if_eq _pau_nao
	npc_msg 48
	wait_button
	closemsg
	releaseall
	end
_pau_nao:
	npc_msg 44
	wait_button
	closemsg
	releaseall
	end
_pau_verde:
	npc_msg 46
	wait_button
	closemsg
	releaseall
	end
_pau_sabe:
	npc_msg 47
	wait_button
	closemsg
	releaseall
	end
	.balign 4
