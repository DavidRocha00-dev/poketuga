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
	.balign 4
