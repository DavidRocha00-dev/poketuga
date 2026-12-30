scr_seq_T20_008:                                  // a saida do laboratorio: a Lyra (ou o Ethan) espera no terraco com o Marill
	scrcmd_609
	lockall
	callstd std_play_friend_music
	apply_movement obj_T20_var_1, lab_repara
	apply_movement obj_T20_follower_mon_static_marill, lab_marill_brinca
	wait_movement
	toggle_following_pokemon_movement 0
	wait_following_pokemon_movement
	following_pokemon_movement 55
	apply_movement obj_player, lab_aproxima
	wait_movement
	wait_following_pokemon_movement
	toggle_following_pokemon_movement 1
	following_pokemon_movement 48
	buffer_players_name 0
	buffer_mon_species_name 1, 0
	gender_msgbox 15, 16
	closemsg
	apply_movement obj_T20_var_1, lab_amigo_vai
	apply_movement obj_T20_follower_mon_static_marill, lab_marill_vai
	wait_movement
	hide_person obj_T20_follower_mon_static_marill
	hide_person obj_T20_var_1
	setflag FLAG_HIDE_NEW_BARK_MARILL
	setflag FLAG_HIDE_NEW_BARK_FRIEND
	callstd std_fade_end_friend_music
	setvar VAR_SCENE_NEW_BARK_TOWN_OW, 2
	releaseall
	end

	.balign 4
lab_repara:
	step 75, 1
	step 63, 1
	step_end
	.balign 4
lab_marill_brinca:
	step 19, 1
	step 17, 1
	step 18, 1
	step 16, 1
	step 49, 2
	step_end
	.balign 4
lab_aproxima:
	step 13, 1
	step 15, 1
	step_end
	.balign 4
lab_amigo_vai:
	step 16, 1
	step 18, 11
	step_end
	.balign 4
lab_marill_vai:
	step 63, 1
	step 18, 12
	step_end
