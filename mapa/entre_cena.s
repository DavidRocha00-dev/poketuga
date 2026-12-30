scr_seq_T20_002:                                  // Entre-os-Rios: ninguem sai sem Pokemon nem sem o Pokegear (nao depende da linha onde o jogador esta)
	scrcmd_609
	lockall
	goto_if_set FLAG_GOT_POKEGEAR, eor_professor
	apply_movement obj_T20_gswoman1, _09B8
	wait_movement
	buffer_players_name 0
	gender_msgbox 1, 2
	wait 20, VAR_SPECIAL_RESULT
	closemsg
	compare VAR_SCENE_NEW_BARK_TOWN_OW, 2
	goto_if_eq eor_sem_pokegear
	npc_msg 3
	closemsg
	apply_movement obj_player, eor_recua
	wait_movement
	npc_msg 4
	wait_button
	closemsg
	releaseall
	end
eor_sem_pokegear:
	npc_msg 10
	closemsg
	toggle_following_pokemon_movement 0
	wait_following_pokemon_movement
	following_pokemon_movement 55
	apply_movement obj_player, eor_recua
	wait_movement
	wait_following_pokemon_movement
	toggle_following_pokemon_movement 1
	following_pokemon_movement 48
	npc_msg 11
	wait_button
	closemsg
	releaseall
	end
eor_professor:                                     // com o Pokegear: o professor vem a correr pela rua do norte e da o numero dele
	npc_msg 17
	closemsg
	apply_movement obj_player, eor_surpresa
	wait_movement
	show_person obj_T20_doctor
	move_person_facing obj_T20_doctor, 701, 0, 393, DIR_NORTH
	apply_movement obj_T20_doctor, eor_prof_chega
	wait_movement
	npc_msg 18
	register_gear_number PHONE_CONTACT_PROF__ELM
	buffer_players_name 0
	npc_msg 19
	play_fanfare SEQ_ME_POKEGEAR_REGIST
	wait_fanfare
	npc_msg 20
	closemsg
	apply_movement obj_T20_doctor, eor_prof_vai
	wait_movement
	hide_person obj_T20_doctor
	setvar VAR_SCENE_NEW_BARK_WEST_EXIT, 1
	releaseall
	end
scr_eor_guarda_porto:
	simple_npc_msg 38
	end
scr_eor_guarda_regua:
	simple_npc_msg 39
	end
scr_eor_capela:
	simple_npc_msg 40
	end
scr_eor_chafariz:
	simple_npc_msg 41
	end
scr_eor_cais:
	simple_npc_msg 42
	end

	.balign 4
eor_recua:
	step 15, 2
	step_end
	.balign 4
eor_surpresa:
	step 3, 1
	step 75, 1
	step 63, 1
	step_end
	.balign 4
eor_prof_chega:
	step 16, 6
	step 18, 1
	step_end
	.balign 4
eor_prof_vai:
	step 15, 1
	step 13, 6
	step_end
