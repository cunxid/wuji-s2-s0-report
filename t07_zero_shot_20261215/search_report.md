Abstention: no candidate was geometrically admitted, and chosen.json contains the library-written empty choice. No bundle is available to freeze or execute.

Requested effect and observed geometry: unscrew the captive battery-cover screw approximately three full turns, open the cover, and put the screwdriver down. The marked image identifies the screwdriver as object 2 and the toy/cover/latch association as 12. The public screw joint has an outward axis [-0.5, -0.866, 0], anchor [-0.1831, -0.1452, 1.024], 1080-degree travel and 1 mm feed per turn. The cover hinge has world axis [0,0,-1], pivot [-0.2373,-0.1231,1.024], and a spring rest at 71.6 degrees. Its actual release condition is unobserved.

The screwdriver mesh has a narrow positive-z shaft and a thin blade whose face normal is approximately local y. The proposed physical axis is local +z through [0.00125,0.00095,0], with the tip pivot [0.00125,0.00095,0.13920128345489502]. Whole-tool transport first changes the observed shaft direction [0.4936902183,0.8645607651,-0.0938332736] to inward [0.5000110004,0.8660190526,0]; the loaded turn then preserves this shaft direction. A -1080-degree own-axis turn corresponds to +1080 about the public outward screw axis, and signed feed +0.001 m per own-axis revolution gives 3 mm outward travel. The complete declared reference includes acquisition, lift, engagement, 12 strokes of -90 degrees, withdrawal, return and sink release on the clear table. Cover opening is conditional on actual screw release and spring response, not certified by this reference.

Pinned experience: digest feb9c0f657cb37301b74e1a91f37820a9b2c1d5f000a59b6bd99144f8609ef1b; query 2295a2c50beaffeaf6bbe30a2000ea633e4bf12406fc0e8acfd3997315e2782e. Returned strategies were axial_tool_roll revision 2 and acquire_before_reorientation revision 1. The loaded scene-ground-start query returned no compatible recipes or measured failure evidence IDs; execution_evidence was insufficient. Therefore no recipe was applied. The library experience_used.json retains the exact query and digest; no unloaded success was inferred for the loaded task.

Candidate count and elapsed time: 5 candidates; 42.659 seconds for the whole search script, including setup and finishing; 28.7599 seconds summed returned CPU/model stage timings. No active-time overrun. workers=1 was used; no child search worker or simulator was started. Stop: conservative active-time guard retained time for finishing and refused to start another measured-duration score. This was one search, with no restart.

Declared bounds are retained in plan.json: usable grasps with fit <=50 mm; independent acquisition along/side offsets [-20,20] mm; persistent raise [0,40] mm; lift [80,140] mm; carry heading [-45,45] degrees while preserving work-axis direction; carry speed [0.06,0.12] m/s; grasp time scale [1,2.2]; turn cycle duration [2,4] s; final center within the declared placement tolerance. The fixed public contact patch was never broadened. Actual coverage was two nominal grasps (g00.p-120, g01.p-078), followed by g00 acquisition offsets along -20 mm, along +20 mm, and side -20 mm. All other tested parameters stayed at 120 mm lift, zero heading/raise, 1.0 grasp timing, 2-second strokes and 0.08 m/s carry. Side +20 mm, raised acquisitions, other grasps, headings and timings remain untested; this is not exhaustive infeasibility evidence.

All failing stages of the initial two candidates were inspected. Both had C=0 due to invalid public body bounds, nonzero I limited by contact/approach joint-speed margins, and unknown F. That public-world refusal cannot be repaired by a later carry heading or by acquisition offsets. The limited follow-up offsets do not establish a repair; the -20 mm along offset additionally exposed conservative tool/flange envelope overlap during the loaded turn at interval 605. The other four candidates retained the public-bounds refusal. No pair-specific geometric correction was invented, and no source, world association or sealed observation was edited.

The explicit axis/line/face reference checks passed in both scene and flat-copy frames for all five candidates. This proves only the proposed axial reference. The generated turn-entry tip reconstructed from the reported physical-axis point and direction is approximately 7.4 mm from the public joint anchor (per-candidate values below). The slot surface/azimuth and actual engagement remain unresolved, so this axial check is not agreement with the complete physical goal. Acquisition K1 also has the logged several-millimetre residual. No offline C admission, loaded-contact delivery, cover opening or final stable set-down is claimed.

First choice C/I/F: none. All candidates C=0, I ranged 0.2724 to 0.6862, and F remained null. Arm margins and dense wrist diagnostics are reference properties, not physical predictions. Acquisition, retention, resisting torque, screw feed, cover release and stable exit remain unknown.

Diagnostics and wrist inspection:
[
  {
    "candidate": 1,
    "grasp": "g00.p-120",
    "C": 0,
    "I": 0.6813,
    "F": null,
    "first_reason": {
      "about": "planner",
      "kind": "refused",
      "says": "refused: ValueError: invalid public body bounds"
    },
    "reference_tip_to_joint_anchor_mm": 7.422,
    "held_wrist": {
      "rows": [
        176,
        1918
      ],
      "net_deg": 6.950732221544473,
      "max_excursion_deg": 11.407480526770884,
      "path_deg": 21.158354854658114,
      "peak_rate_deg_s": 26.412476818172074
    }
  },
  {
    "candidate": 2,
    "grasp": "g01.p-078",
    "C": 0,
    "I": 0.2724,
    "F": null,
    "first_reason": {
      "about": "planner",
      "kind": "refused",
      "says": "refused: ValueError: invalid public body bounds"
    },
    "reference_tip_to_joint_anchor_mm": 7.261,
    "held_wrist": {
      "rows": [
        136,
        1901
      ],
      "net_deg": 14.801913876357899,
      "max_excursion_deg": 17.549478735807885,
      "path_deg": 28.296425404244857,
      "peak_rate_deg_s": 54.5391830492722
    }
  },
  {
    "candidate": 3,
    "grasp": "g00.p-120",
    "C": 0,
    "I": 0.6831,
    "F": null,
    "first_reason": {
      "about": "clear",
      "kind": "loaded_turn_flange_check_refused",
      "says": "conservative tool/flange envelope overlap at interval 605"
    },
    "reference_tip_to_joint_anchor_mm": 7.422,
    "held_wrist": {
      "rows": [
        176,
        1918
      ],
      "net_deg": 6.950732221544473,
      "max_excursion_deg": 11.407480526770884,
      "path_deg": 21.158354854658114,
      "peak_rate_deg_s": 26.412476818172074
    }
  },
  {
    "candidate": 4,
    "grasp": "g00.p-120",
    "C": 0,
    "I": 0.682,
    "F": null,
    "first_reason": {
      "about": "planner",
      "kind": "refused",
      "says": "refused: ValueError: invalid public body bounds"
    },
    "reference_tip_to_joint_anchor_mm": 7.422,
    "held_wrist": {
      "rows": [
        176,
        1918
      ],
      "net_deg": 6.950732221544473,
      "max_excursion_deg": 11.407480526770884,
      "path_deg": 21.158354854658114,
      "peak_rate_deg_s": 26.412476818172074
    }
  },
  {
    "candidate": 5,
    "grasp": "g00.p-120",
    "C": 0,
    "I": 0.6862,
    "F": null,
    "first_reason": {
      "about": "planner",
      "kind": "refused",
      "says": "refused: ValueError: invalid public body bounds"
    },
    "reference_tip_to_joint_anchor_mm": 7.422,
    "held_wrist": {
      "rows": [
        176,
        1918
      ],
      "net_deg": 6.950732221544473,
      "max_excursion_deg": 11.407480526770884,
      "path_deg": 21.158354854658114,
      "peak_rate_deg_s": 26.412476818172074
    }
  }
]

Skipped/unavailable: no simulator, policy, native execution, rehearsal, old attempts, judged/private/task data or historical hand cards were read or run. No source edits were made. Runtime-generated public bounds remain a blocking admission limitation; untested candidates and physical success remain unknown. The operator must preserve this abstention rather than execute a substitute.
