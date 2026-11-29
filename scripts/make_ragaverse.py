"""
RagaVerse - Discover the World of Indian Classical Music
Music Blocks Project Generator Script

Generates examples/ragaverse.html with:
- 20 modular, reusable Action stacks (Mohanam, Hamsadhwani, Shankarabharanam, Shared)
- Central RagaVerse_Main orchestration stack using nameddo and repeat blocks
- Real-time turtle graphics mandala visualizer via on-every-note-do
- Dedicated interactive explorer stacks
- 100% verified symmetric connections across all docks
"""

import json
import os

class MusicBlocksProjectBuilder:
    def __init__(self):
        self.blocks = []
        self.next_id = 0

    def alloc(self):
        idx = self.next_id
        self.next_id += 1
        return idx

    def add(self, blk_data, x, y, conns):
        idx = self.alloc()
        self.blocks.append([idx, blk_data, x, y, conns])
        return idx

    def add_start(self, x, y, collapsed=False):
        # start clamp block: conns [None, first_child, None]
        st_id = self.alloc()
        meta = {
            "id": 1623616885500 + st_id,
            "collapsed": collapsed,
            "xcor": 0,
            "ycor": 0,
            "heading": 0,
            "color": 25,
            "shade": 80,
            "pensize": 4,
            "grey": 100
        }
        self.blocks.append([st_id, ["start", meta], x, y, [None, None, None]])
        return st_id

    def add_settimbre(self, voice, parent_id, x, y):
        # clamp block: conns [parent, voicename, first_child_in_clamp, continuation_hidden]
        stim_id = self.alloc()
        vn_id = self.alloc()
        hid_id = self.alloc()

        self.blocks.append([stim_id, ["settimbre", {}], x, y, [parent_id, vn_id, None, hid_id]])
        self.blocks.append([vn_id, ["voicename", {"value": voice}], x + 90, y, [stim_id]])
        self.blocks.append([hid_id, "hidden", x, y + 40, [stim_id, None]])
        return stim_id, hid_id

    def add_everybeatdo(self, action_name, parent_id, x, y):
        # flow block: conns [parent, text_blk, next_blk]
        eb_id = self.alloc()
        txt_id = self.alloc()
        self.blocks.append([eb_id, ["everybeatdo", {}], x, y, [parent_id, txt_id, None]])
        self.blocks.append([txt_id, ["text", {"value": action_name}], x + 140, y, [eb_id]])
        return eb_id

    def add_nameddo(self, action_name, parent_id, x, y):
        # flow block: conns [parent, next_blk]
        return self.add(["nameddo", {"value": action_name}], x, y, [parent_id, None])

    def add_repeat(self, count, parent_id, x, y):
        # clamp block: conns [parent, count_num, first_child, continuation_next]
        rep_id = self.alloc()
        num_id = self.alloc()
        self.blocks.append([rep_id, "repeat", x, y, [parent_id, num_id, None, None]])
        self.blocks.append([num_id, ["number", {"value": count}], x + 80, y, [rep_id]])
        return rep_id

    def add_forward(self, dist, parent_id, x, y):
        fwd_id = self.alloc()
        num_id = self.alloc()
        self.blocks.append([fwd_id, "forward", x, y, [parent_id, num_id, None]])
        self.blocks.append([num_id, ["number", {"value": dist}], x + 80, y, [fwd_id]])
        return fwd_id

    def add_right(self, angle, parent_id, x, y):
        rt_id = self.alloc()
        num_id = self.alloc()
        self.blocks.append([rt_id, "right", x, y, [parent_id, num_id, None]])
        self.blocks.append([num_id, ["number", {"value": angle}], x + 80, y, [rt_id]])
        return rt_id

    def add_arc(self, angle, radius, parent_id, x, y):
        arc_id = self.alloc()
        a_id = self.alloc()
        r_id = self.alloc()
        self.blocks.append([arc_id, ["arc", {}], x, y, [parent_id, a_id, r_id, None]])
        self.blocks.append([a_id, ["number", {"value": angle}], x + 80, y, [arc_id]])
        self.blocks.append([r_id, ["number", {"value": radius}], x + 80, y + 30, [arc_id]])
        return arc_id

    def add_setcolor(self, color, parent_id, x, y):
        sc_id = self.alloc()
        num_id = self.alloc()
        self.blocks.append([sc_id, "setcolor", x, y, [parent_id, num_id, None]])
        self.blocks.append([num_id, ["number", {"value": color}], x + 80, y, [sc_id]])
        return sc_id

    def add_setpensize(self, size, parent_id, x, y):
        sp_id = self.alloc()
        num_id = self.alloc()
        self.blocks.append([sp_id, "setpensize", x, y, [parent_id, num_id, None]])
        self.blocks.append([num_id, ["number", {"value": size}], x + 80, y, [sp_id]])
        return sp_id

    def add_action_header(self, name, x, y, collapsed=False):
        # returns (action_id, hidden_id)
        # action clamp: conns [None, text_id, hidden_id, None]
        act_id = self.alloc()
        txt_id = self.alloc()
        hid_id = self.alloc()
        self.blocks.append([act_id, ["action", {"collapsed": collapsed}], x, y, [None, txt_id, hid_id, None]])
        self.blocks.append([txt_id, ["text", {"value": name}], x + 130, y + 9, [act_id]])
        self.blocks.append([hid_id, "hidden", x + 14, y + 41, [act_id, None]])
        return act_id, hid_id

    def add_note(self, sol, oct_num, denom, parent_id, x, y):
        # 9 blocks: newnote, divide, num(1), num(denom), vspace, pitch, solfege, octave, hidden
        base = self.alloc()
        div_id = self.alloc()
        n1_id = self.alloc()
        n2_id = self.alloc()
        vs_id = self.alloc()
        pt_id = self.alloc()
        sol_id = self.alloc()
        oct_id = self.alloc()
        hid_id = self.alloc()

        self.blocks.append([base, ["newnote", {"collapsed": False}], x, y, [parent_id, div_id, vs_id, hid_id]])
        self.blocks.append([div_id, "divide", x + 100, y, [base, n1_id, n2_id]])
        self.blocks.append([n1_id, ["number", {"value": 1}], x + 180, y, [div_id]])
        self.blocks.append([n2_id, ["number", {"value": denom}], x + 180, y + 30, [div_id]])
        self.blocks.append([vs_id, "vspace", x + 20, y + 30, [base, pt_id]])
        self.blocks.append([pt_id, "pitch", x + 20, y + 60, [vs_id, sol_id, oct_id, None]])
        self.blocks.append([sol_id, ["solfege", {"value": sol}], x + 100, y + 60, [pt_id]])
        self.blocks.append([oct_id, ["number", {"value": oct_num}], x + 100, y + 90, [pt_id]])
        self.blocks.append([hid_id, "hidden", x, y + 100, [base, None]])
        return base, hid_id

    def add_note_sequence(self, notes, parent_id, start_x, start_y):
        # builds a sequence of notes chained through their hidden continuation blocks
        # returns (first_note_id, last_hidden_id)
        first_note_id = None
        last_hid = None
        curr_parent = parent_id

        for i, (sol, oct_num, denom) in enumerate(notes):
            y_pos = start_y + i * 35
            note_id, hid_id = self.add_note(sol, oct_num, denom, curr_parent, start_x, y_pos)
            if i == 0:
                first_note_id = note_id
            if curr_parent != parent_id:
                # previous note's hidden continuation connects to this note
                self.blocks[curr_parent][4][1] = note_id
            curr_parent = hid_id
            last_hid = hid_id

        return first_note_id, last_hid

    def add_action_with_notes(self, name, notes, x, y, collapsed=False):
        # builds an Action stack containing a note sequence
        act_id, hid_id = self.add_action_header(name, x, y, collapsed=collapsed)
        first_note_id, last_hid = self.add_note_sequence(notes, hid_id, x + 20, y + 60)
        self.blocks[hid_id][4][1] = first_note_id
        return act_id

    def validate(self):
        for idx, b in enumerate(self.blocks):
            assert b[0] == idx, f"Index mismatch at {idx}: block id is {b[0]}"
            for dock_idx, c in enumerate(b[4]):
                if c is not None:
                    assert 0 <= c < len(self.blocks), f"Out of range conn {c} in block {idx} dock {dock_idx}"
                    assert idx in self.blocks[c][4], (
                        f"Asymmetry: block {idx} dock {dock_idx} -> {c}, "
                        f"but block {c} conns {self.blocks[c][4]} does not point back to {idx}"
                    )
        print(f"Validation passed: {len(self.blocks)} blocks verified with 100% symmetric connections!")


def build_ragaverse_project():
    builder = MusicBlocksProjectBuilder()

    # =========================================================================
    # 1. SHARED ACTION DEFINITIONS
    # =========================================================================

    # --- Action: Play_Sa (Fundamental Tonic) ---
    # Sa (C4) in whole note duration (1/1)
    notes_sa = [("do", 4, 1)]
    builder.add_action_with_notes("Play_Sa", notes_sa, 450, 50, collapsed=True)

    # --- Action: Play_Sa_Pa_Drone (Fundamental + Fifth Tanpura Reference) ---
    # Sa (C4, 1/2) -> Pa (G4, 1/2) -> Sa (C4, 1/1)
    notes_drone = [
        ("do", 4, 2),
        ("sol", 4, 2),
        ("do", 4, 1)
    ]
    builder.add_action_with_notes("Play_Sa_Pa_Drone", notes_drone, 450, 300, collapsed=True)

    # --- Action: Play_Intro (RagaVerse Opening Fanfare) ---
    # Welcoming celebratory motif introducing the classical universe
    notes_intro = [
        ("do", 4, 4),
        ("sol", 4, 4),
        ("do", 5, 2),
        ("sol", 4, 4),
        ("do", 4, 1)
    ]
    builder.add_action_with_notes("Play_Intro", notes_intro, 450, 600, collapsed=True)

    # --- Action: Play_Closing (Mangalam Resolution) ---
    # Auspicious closing cadence weaving Mohanam, Hamsadhwani & Shankarabharanam to tonic Sa
    notes_closing = [
        ("do", 4, 4),
        ("mi", 4, 4),
        ("sol", 4, 4),
        ("ti", 4, 4),
        ("do", 5, 2),
        ("la", 4, 4),
        ("sol", 4, 4),
        ("mi", 4, 4),
        ("re", 4, 4),
        ("do", 4, 1)
    ]
    builder.add_action_with_notes("Play_Closing", notes_closing, 450, 950, collapsed=True)

    # --- Action: Visualize_Note (Synchronized Graphics Grand Lotus Mandala Petal) ---
    # Triggered automatically on every note played via everybeatdo
    # Draws a large, majestic ornamental lotus petal geometry reacting to playback
    act_vis_id, act_vis_hid = builder.add_action_header("Visualize_Note", 450, 1450, collapsed=False)
    x_v, y_v = 450, 1510
    # setpensize(5) -> forward(90) -> right(45) -> forward(45) -> right(135) -> forward(45) -> right(45) -> forward(90) -> right(65)
    ps = builder.add_setpensize(5, act_vis_hid, x_v, y_v)
    builder.blocks[act_vis_hid][4][1] = ps

    f1 = builder.add_forward(90, ps, x_v, y_v + 40)
    builder.blocks[ps][4][2] = f1

    r1 = builder.add_right(45, f1, x_v, y_v + 80)
    builder.blocks[f1][4][2] = r1

    f2 = builder.add_forward(45, r1, x_v, y_v + 120)
    builder.blocks[r1][4][2] = f2

    r2 = builder.add_right(135, f2, x_v, y_v + 160)
    builder.blocks[f2][4][2] = r2

    f3 = builder.add_forward(45, r2, x_v, y_v + 200)
    builder.blocks[r2][4][2] = f3

    r3 = builder.add_right(45, f3, x_v, y_v + 240)
    builder.blocks[f3][4][2] = r3

    f4 = builder.add_forward(90, r3, x_v, y_v + 280)
    builder.blocks[r3][4][2] = f4

    r4 = builder.add_right(65, f4, x_v, y_v + 320)
    builder.blocks[f4][4][2] = r4


    # =========================================================================
    # 2. RAGA MOHANAM ACTIONS (Audav-Audav: S R2 G3 P D2 S')
    # =========================================================================
    # Arohana: Sa - Ri2 - Ga3 - Pa - Dha2 - Sa'
    notes_moh_aro = [
        ("do", 4, 2), ("re", 4, 2), ("mi", 4, 2), ("sol", 4, 2), ("la", 4, 2), ("do", 5, 1)
    ]
    builder.add_action_with_notes("Mohanam_Arohana", notes_moh_aro, 900, 50, collapsed=True)

    # Avarohana: Sa' - Dha2 - Pa - Ga3 - Ri2 - Sa
    notes_moh_ava = [
        ("do", 5, 2), ("la", 4, 2), ("sol", 4, 2), ("mi", 4, 2), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Mohanam_Avarohana", notes_moh_ava, 900, 450, collapsed=True)

    # Phrase 1: Signature Jiva Svara motif (Ga-Ri-Sa-Dha_low-Sa-Ri-Ga)
    notes_moh_p1 = [
        ("mi", 4, 4), ("re", 4, 4), ("do", 4, 4), ("la", 3, 2),
        ("do", 4, 4), ("re", 4, 4), ("mi", 4, 2)
    ]
    builder.add_action_with_notes("Mohanam_Phrase_1", notes_moh_p1, 900, 850, collapsed=True)

    # Phrase 2: Upper Tara Sthayi Sancharam (Pa-Dha-Sa'-Dha-Pa-Ga-Ri-Sa)
    notes_moh_p2 = [
        ("sol", 4, 4), ("la", 4, 4), ("do", 5, 4), ("la", 4, 4),
        ("sol", 4, 4), ("mi", 4, 4), ("re", 4, 4), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Mohanam_Phrase_2", notes_moh_p2, 900, 1300, collapsed=True)

    # Alap: Meditative prolonged phrases
    notes_moh_alap = [
        ("do", 4, 2), ("re", 4, 2), ("mi", 4, 1),
        ("sol", 4, 2), ("la", 4, 2), ("sol", 4, 2), ("mi", 4, 2), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Mohanam_Alap", notes_moh_alap, 900, 1800, collapsed=True)


    # =========================================================================
    # 3. RAGA HAMSADHWANI ACTIONS (Audav-Audav: S R2 G3 P N3 S')
    # =========================================================================
    # Arohana: Sa - Ri2 - Ga3 - Pa - Ni3 - Sa' (Kakali Nishada = ti)
    notes_ham_aro = [
        ("do", 4, 2), ("re", 4, 2), ("mi", 4, 2), ("sol", 4, 2), ("ti", 4, 2), ("do", 5, 1)
    ]
    builder.add_action_with_notes("Hamsadhwani_Arohana", notes_ham_aro, 1350, 50, collapsed=True)

    # Avarohana: Sa' - Ni3 - Pa - Ga3 - Ri2 - Sa
    notes_ham_ava = [
        ("do", 5, 2), ("ti", 4, 2), ("sol", 4, 2), ("mi", 4, 2), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Hamsadhwani_Avarohana", notes_ham_ava, 1350, 450, collapsed=True)

    # Phrase 1: The immortal Vatapi Ganapatim signature phrase
    # Ga3 - Pa - Ni3 - Sa' - Ni3 - Pa - Ga3 - Ri2 - Sa
    notes_ham_p1 = [
        ("mi", 4, 4), ("sol", 4, 4), ("ti", 4, 4), ("do", 5, 2),
        ("ti", 4, 4), ("sol", 4, 4), ("mi", 4, 4), ("re", 4, 4), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Hamsadhwani_Phrase_1", notes_ham_p1, 1350, 850, collapsed=True)

    # Phrase 2: Dynamic ascending leap to Tara Sa
    # Sa - Ri2 - Ga3 - Ri2 - Ga3 - Pa - Ni3 - Sa'
    notes_ham_p2 = [
        ("do", 4, 4), ("re", 4, 4), ("mi", 4, 4), ("re", 4, 4),
        ("mi", 4, 4), ("sol", 4, 4), ("ti", 4, 4), ("do", 5, 1)
    ]
    builder.add_action_with_notes("Hamsadhwani_Phrase_2", notes_ham_p2, 1350, 1300, collapsed=True)

    # Alap: Deep meditative exploration
    notes_ham_alap = [
        ("do", 4, 2), ("mi", 4, 1), ("sol", 4, 2), ("ti", 4, 1),
        ("do", 5, 1), ("ti", 4, 2), ("sol", 4, 2), ("mi", 4, 2), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Hamsadhwani_Alap", notes_ham_alap, 1350, 1800, collapsed=True)


    # =========================================================================
    # 4. RAGA SHANKARABHARANAM ACTIONS (Sampoorna: S R2 G3 M1 P D2 N3 S')
    # =========================================================================
    # Arohana: Sa - Ri2 - Ga3 - Ma1 - Pa - Dha2 - Ni3 - Sa'
    notes_shan_aro = [
        ("do", 4, 2), ("re", 4, 2), ("mi", 4, 2), ("fa", 4, 2),
        ("sol", 4, 2), ("la", 4, 2), ("ti", 4, 2), ("do", 5, 1)
    ]
    builder.add_action_with_notes("Shankarabharanam_Arohana", notes_shan_aro, 1800, 50, collapsed=True)

    # Avarohana: Sa' - Ni3 - Dha2 - Pa - Ma1 - Ga3 - Ri2 - Sa
    notes_shan_ava = [
        ("do", 5, 2), ("ti", 4, 2), ("la", 4, 2), ("sol", 4, 2),
        ("fa", 4, 2), ("mi", 4, 2), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Shankarabharanam_Avarohana", notes_shan_ava, 1800, 550, collapsed=True)

    # Phrase 1: Signature Purvanga glide (S - R2 - G3 - M1 - P - M1 - G3 - R2 - S)
    notes_shan_p1 = [
        ("do", 4, 4), ("re", 4, 4), ("mi", 4, 4), ("fa", 4, 4),
        ("sol", 4, 2), ("fa", 4, 4), ("mi", 4, 4), ("re", 4, 4), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Shankarabharanam_Phrase_1", notes_shan_p1, 1800, 1050, collapsed=True)

    # Phrase 2: Majestic Uttaranga & Tara Sthayi (P - D2 - N3 - S' - R2' - S' - N3 - D2 - P)
    notes_shan_p2 = [
        ("sol", 4, 4), ("la", 4, 4), ("ti", 4, 4), ("do", 5, 4),
        ("re", 5, 4), ("do", 5, 2), ("ti", 4, 4), ("la", 4, 4), ("sol", 4, 1)
    ]
    builder.add_action_with_notes("Shankarabharanam_Phrase_2", notes_shan_p2, 1800, 1550, collapsed=True)

    # Alap: Regal exposition
    notes_shan_alap = [
        ("do", 4, 2), ("mi", 4, 2), ("sol", 4, 1),
        ("la", 4, 4), ("ti", 4, 4), ("do", 5, 1),
        ("ti", 4, 4), ("la", 4, 4), ("sol", 4, 2),
        ("fa", 4, 4), ("mi", 4, 4), ("re", 4, 2), ("do", 4, 1)
    ]
    builder.add_action_with_notes("Shankarabharanam_Alap", notes_shan_alap, 1800, 2100, collapsed=True)


    # =========================================================================
    # 5. MAIN ORCHESTRATION STACK: RagaVerse_Main
    # =========================================================================
    # Coordinates the complete educational exploration using reusable Action calls:
    # 1. Sets instrument to Flute
    # 2. Registers on-every-note-do("Visualize_Note")
    # 3. Plays Intro & Drone
    # 4. Mohanam: Arohana -> Avarohana -> Phrase 1 -> Phrase 2
    # 5. Sets color for Hamsadhwani
    # 6. Hamsadhwani: Arohana -> Avarohana -> Phrase 1 -> Phrase 2
    # 7. Sets color for Shankarabharanam
    # 8. Shankarabharanam: Arohana -> Avarohana -> Phrase 1 -> Phrase 2
    # 9. Concluding Mangalam cadence

    main_start = builder.add_start(50, 50, collapsed=False)
    x_m, y_m = 50, 100

    # settimbre("flute")
    stim_id, stim_hid = builder.add_settimbre("flute", main_start, x_m, y_m)
    builder.blocks[main_start][4][1] = stim_id

    # on-every-note-do("Visualize_Note") inside settimbre clamp
    ebd = builder.add_everybeatdo("Visualize_Note", stim_id, x_m, y_m + 50)
    builder.blocks[stim_id][4][2] = ebd

    # Palette color 25 (Golden Amber for Mohanam)
    sc_moh = builder.add_setcolor(25, ebd, x_m, y_m + 90)
    builder.blocks[ebd][4][2] = sc_moh

    # Sequential actions invoked via nameddo:
    actions_sequence = [
        "Play_Intro",
        "Play_Sa_Pa_Drone",
        "Mohanam_Arohana",
        "Mohanam_Avarohana",
        "Mohanam_Phrase_1",
        "Mohanam_Phrase_2",
    ]

    curr_p = sc_moh
    curr_y = y_m + 130
    for act_name in actions_sequence:
        nd = builder.add_nameddo(act_name, curr_p, x_m, curr_y)
        builder.blocks[curr_p][4][2 if curr_p == sc_moh else 1] = nd
        curr_p = nd
        curr_y += 35

    # Switch color to 10 (Ruby / Crimson for Hamsadhwani)
    sc_ham = builder.add_setcolor(10, curr_p, x_m, curr_y)
    builder.blocks[curr_p][4][1] = sc_ham
    curr_p = sc_ham
    curr_y += 40

    ham_sequence = [
        "Hamsadhwani_Arohana",
        "Hamsadhwani_Avarohana",
        "Hamsadhwani_Phrase_1",
        "Hamsadhwani_Phrase_2"
    ]
    for act_name in ham_sequence:
        nd = builder.add_nameddo(act_name, curr_p, x_m, curr_y)
        builder.blocks[curr_p][4][2 if curr_p == sc_ham else 1] = nd
        curr_p = nd
        curr_y += 35

    # Switch color to 60 (Royal Sapphire Blue for Shankarabharanam)
    sc_shan = builder.add_setcolor(60, curr_p, x_m, curr_y)
    builder.blocks[curr_p][4][1] = sc_shan
    curr_p = sc_shan
    curr_y += 40

    shan_sequence = [
        "Shankarabharanam_Arohana",
        "Shankarabharanam_Avarohana",
        "Shankarabharanam_Phrase_1",
        "Shankarabharanam_Phrase_2",
        "Play_Closing"
    ]
    for act_name in shan_sequence:
        nd = builder.add_nameddo(act_name, curr_p, x_m, curr_y)
        builder.blocks[curr_p][4][2 if curr_p == sc_shan else 1] = nd
        curr_p = nd
        curr_y += 35


    # =========================================================================
    # 6. DEDICATED INTERACTIVE EXPLORER STACKS
    # =========================================================================
    # Mentors and students can click each stack independently to explore specific ragas

    # --- Explorer 1: Explore Mohanam ---
    st_moh = builder.add_start(50, 750, collapsed=False)
    nd_m1 = builder.add_nameddo("Mohanam_Alap", st_moh, 50, 790)
    builder.blocks[st_moh][4][1] = nd_m1
    nd_m2 = builder.add_nameddo("Mohanam_Phrase_1", nd_m1, 50, 825)
    builder.blocks[nd_m1][4][1] = nd_m2

    # --- Explorer 2: Explore Hamsadhwani ---
    st_ham = builder.add_start(50, 900, collapsed=False)
    nd_h1 = builder.add_nameddo("Hamsadhwani_Alap", st_ham, 50, 940)
    builder.blocks[st_ham][4][1] = nd_h1
    nd_h2 = builder.add_nameddo("Hamsadhwani_Phrase_1", nd_h1, 50, 975)
    builder.blocks[nd_h1][4][1] = nd_h2

    # --- Explorer 3: Explore Shankarabharanam ---
    st_shan = builder.add_start(50, 1050, collapsed=False)
    nd_s1 = builder.add_nameddo("Shankarabharanam_Alap", st_shan, 50, 1090)
    builder.blocks[st_shan][4][1] = nd_s1
    nd_s2 = builder.add_nameddo("Shankarabharanam_Phrase_1", nd_s1, 50, 1125)
    builder.blocks[nd_s1][4][1] = nd_s2

    # --- Explorer 4: Dedicated Raga Mandala Visualizer ---
    # Repeats Visualize_Note 12 times rotating 30 degrees to blossom a full Indian mandala
    st_man = builder.add_start(50, 1200, collapsed=False)
    rep_man = builder.add_repeat(12, st_man, 50, 1240)
    builder.blocks[st_man][4][1] = rep_man

    nd_vis = builder.add_nameddo("Visualize_Note", rep_man, 50, 1280)
    builder.blocks[rep_man][4][2] = nd_vis

    rt_man = builder.add_right(30, nd_vis, 50, 1315)
    builder.blocks[nd_vis][4][1] = rt_man


    # =========================================================================
    # 7. RIGOROUS VALIDATION
    # =========================================================================
    builder.validate()

    # =========================================================================
    # 8. EXPORT STANDALONE HTML PROJECT FILE
    # =========================================================================
    code_json = json.dumps(builder.blocks)

    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, minimum-scale=1.0">
    <title>RagaVerse - Discover Indian Classical Music (Sugar Labs Music Blocks)</title>
    <meta name="description" content="An interactive Indian classical music experience built with native Music Blocks Action stacks, featuring Ragas Mohanam, Hamsadhwani, Shankarabharanam, and real-time graphics mandala visualization.">
    <meta property="og:site_name" content="Music Blocks"/>
    <meta property="og:type" content="website"/>
    <meta property="og:title" content="Music Blocks Project - RagaVerse"/>
    <meta property="og:description" content="Discover Indian Classical Music through modular Action blocks, authentic Carnatic ragas, and synchronized geometry in Music Blocks."/>
    <style>
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}
        body {{
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #311042 100%);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            color: #f1f5f9;
            min-height: 100vh;
            padding: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        #container {{
            background: rgba(30, 41, 59, 0.85);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 16px;
            max-width: 960px;
            width: 100%;
            padding: 36px 40px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        }}
        .header {{
            text-align: center;
            margin-bottom: 28px;
        }}
        .badge {{
            display: inline-block;
            background: linear-gradient(90deg, #f59e0b, #ec4899);
            color: #ffffff;
            font-size: 12px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            padding: 4px 14px;
            border-radius: 9999px;
            margin-bottom: 12px;
        }}
        h1 {{
            font-size: 32px;
            font-weight: 800;
            letter-spacing: -0.5px;
            background: linear-gradient(to right, #fbbf24, #f472b6, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }}
        .subtitle {{
            color: #94a3b8;
            font-size: 16px;
            font-weight: 400;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 16px;
            margin: 24px 0;
        }}
        .card {{
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            padding: 18px 20px;
        }}
        .card h3 {{
            font-size: 18px;
            color: #38bdf8;
            margin-bottom: 6px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .card p {{
            font-size: 13px;
            color: #cbd5e1;
            line-height: 1.5;
        }}
        .card .swaras {{
            font-family: monospace;
            font-size: 12px;
            background: rgba(0, 0, 0, 0.3);
            padding: 4px 8px;
            border-radius: 6px;
            margin-top: 8px;
            color: #fde047;
            display: block;
        }}
        .instructions {{
            background: rgba(245, 158, 11, 0.1);
            border-left: 4px solid #f59e0b;
            padding: 16px 20px;
            border-radius: 8px;
            margin-bottom: 24px;
        }}
        .instructions h4 {{
            color: #fbbf24;
            font-size: 15px;
            margin-bottom: 4px;
        }}
        .instructions p {{
            font-size: 13px;
            color: #e2e8f0;
            line-height: 1.5;
        }}
        .code-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 8px;
        }}
        .code-header span {{
            font-size: 13px;
            font-weight: 600;
            color: #94a3b8;
        }}
        .btn {{
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: #f1f5f9;
            padding: 4px 12px;
            border-radius: 6px;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.2s;
        }}
        .btn:hover {{
            background: rgba(255, 255, 255, 0.2);
        }}
        .code {{
            background: #090d16;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 14px 18px;
            font-family: "Fira Code", monospace;
            font-size: 11px;
            color: #a5b4fc;
            max-height: 140px;
            overflow-y: auto;
            word-break: break-all;
            line-height: 1.45;
        }}
        footer {{
            text-align: center;
            margin-top: 24px;
            font-size: 12px;
            color: #64748b;
        }}
    </style>
</head>
<body>
    <div id="container">
        <div class="header">
            <span class="badge">Sugar Labs &bull; Music Blocks 3.x</span>
            <h1 id="title">RagaVerse: Indian Classical Music Explorer</h1>
            <p class="subtitle">An interactive pedagogical project showcasing modular Action blocks & synchronized mandala visualizations</p>
        </div>

        <div class="instructions">
            <h4>How to Run in Music Blocks:</h4>
            <p>1. Open Music Blocks in your browser (e.g., <a href="http://localhost:3000" target="_blank" style="color:#38bdf8;">http://localhost:3000</a> or <a href="https://musicblocks.sugarlabs.org" target="_blank" style="color:#38bdf8;">musicblocks.sugarlabs.org</a>).<br>
               2. Drag and drop this file directly onto the canvas, or click <strong>Load project from files</strong>.<br>
               3. Click the green <strong>Play</strong> button on <code>RagaVerse_Main</code>, or click any individual Action stack to explore specific phrases!</p>
        </div>

        <div class="grid">
            <div class="card">
                <h3><span>&#x1F3BC;</span> Raga Mohanam</h3>
                <p>Audav-Audav pentatonic raga (Bhupali equivalent). Joyous and radiant.</p>
                <span class="swaras">Arohana: S R2 G3 P D2 S'<br>Avarohana: S' D2 P G3 R2 S</span>
            </div>
            <div class="card">
                <h3><span>&#x1F3BA;</span> Raga Hamsadhwani</h3>
                <p>Pentatonic raga with Kakali Nishada (Major 7th). Auspicious and energizing.</p>
                <span class="swaras">Arohana: S R2 G3 P N3 S'<br>Avarohana: S' N3 P G3 R2 S</span>
            </div>
            <div class="card">
                <h3><span>&#x1F3BB;</span> Shankarabharanam</h3>
                <p>29th Melakarta (Major scale equivalent). The monumental king of ragas.</p>
                <span class="swaras">Arohana: S R2 G3 M1 P D2 N3 S'<br>Avarohana: S' N3 D2 P M1 G3 R2 S</span>
            </div>
        </div>

        <div class="code-header">
            <span>Project Block Network ({len(builder.blocks)} blocks verified)</span>
            <button class="btn" id="showhide" onclick="toggle()">Hide Code</button>
        </div>
        <div class="code">{code_json}</div>

        <footer>
            Built with modular Action Blocks, Solfege Pitch Mapping, and Reactive Graphics for Sugar Labs Music Blocks.
        </footer>
    </div>

    <script type="text/javascript">
        function toggle() {{
            var el = document.getElementsByClassName("code")[0];
            var btn = document.getElementById("showhide");
            if (el.style.display === "none") {{
                el.style.display = "block";
                btn.textContent = "Hide Code";
            }} else {{
                el.style.display = "none";
                btn.textContent = "Show Code";
            }}
        }}
        var name = "RagaVerse";
        var prefix = "Music Blocks Project - ";
        document.title = prefix + name;
    </script>
</body>
</html>
'''

    output_path = "examples/ragaverse.html"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Successfully generated {output_path} with {len(builder.blocks)} blocks!")
    return len(builder.blocks)


if __name__ == "__main__":
    build_ragaverse_project()
