scr_seq_T20_003:                                  // a saida de casa: o Marill vem a correr pela rua, a Lyra (ou o Ethan) vem atras dele
	scrcmd_609
	lockall
	clearflag FLAG_HIDE_NEW_BARK_MARILL
	show_person obj_T20_follower_mon_static_marill
	move_person_facing obj_T20_follower_mon_static_marill, 697, 0, 395, DIR_WEST
	release obj_T20_follower_mon_static_marill
	apply_movement obj_T20_follower_mon_static_marill, casa_marill_vem
	wait_movement
	play_cry SPECIES_MARILL, 0
	apply_movement obj_player, casa_olha_marill
	apply_movement obj_T20_follower_mon_static_marill, casa_marill_salta
	wait_movement
	clearflag FLAG_HIDE_NEW_BARK_FRIEND
	show_person obj_T20_var_1
	move_person_facing obj_T20_var_1, 697, 0, 395, DIR_WEST
	callstd std_play_friend_music
	apply_movement obj_T20_var_1, casa_amigo_vem
	wait_movement
	apply_movement obj_player, casa_olha_sul
	wait_movement
	buffer_players_name 0
	gender_msgbox 43, 44
	closemsg
	apply_movement obj_T20_var_1, casa_amigo_vai
	apply_movement obj_T20_follower_mon_static_marill, casa_marill_vai
	wait_movement
	callstd std_fade_end_friend_music
	setvar VAR_SCENE_PLAYERS_HOUSE_1F, 2
	hide_person obj_T20_follower_mon_static_marill
	hide_person obj_T20_var_1
	setflag FLAG_HIDE_NEW_BARK_MARILL
	setflag FLAG_HIDE_NEW_BARK_FRIEND
	releaseall
	end

	.balign 4
casa_marill_vem:
	step 18, 11
	step 16, 2
	step 3, 1
	step_end
	.balign 4
casa_marill_salta:
	step 51, 3
	step_end
	.balign 4
casa_olha_marill:
	step 75, 1
	step 2, 1
	step_end
	.balign 4
casa_olha_sul:
	step 1, 1
	step_end
	.balign 4
casa_amigo_vem:
	step 18, 10
	step 16, 1
	step_end
	.balign 4
casa_amigo_vai:
	step 13, 1
	step 19, 11
	step_end
	.balign 4
casa_marill_vai:
	step 17, 2
	step 19, 11
	step_end
