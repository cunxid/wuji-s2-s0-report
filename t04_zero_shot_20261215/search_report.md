Offline first-choice search for t04_pull_nail

```json
{
  "requested_effect": {
    "kind": "face_direction",
    "shaft_direction": "preserved",
    "axis_convention": "physical_handle_centerline",
    "axis_own": [
      0,
      0,
      1
    ],
    "point_own_m": [
      0.0,
      0.0,
      0.05
    ],
    "working_face_own": [
      0,
      -1,
      0
    ],
    "degrees": -90,
    "initialization": "scene_ground_start",
    "support": "horizontal_table",
    "load": "unloaded",
    "command_mode": "object"
  },
  "physical_geometry": {
    "claw_tip_own": [
      0.0,
      -0.09309,
      0.1773
    ],
    "crown_pivot_own": [
      0.0,
      -0.02,
      0.2061
    ],
    "nail_head_top_z": 0.9416,
    "board_surface_z": 0.93,
    "nail_travel_mm": 15.5
  },
  "query_id": "18348c3629a09a468ff42e5b2d7d2d985c30989ee87762286bad952a9b95126b",
  "strategies": [
    {
      "strategy_id": "axial_tool_roll",
      "revision": 2,
      "text": "When the working face must change direction while the shaft direction stays fixed, rotate about the physical handle centerline. Identify the axis, a point on that line and working face from geometry. A shaft-direction change needs preceding whole-tool motion; translation needs no roll. Match an acquisition/turn recipe and preserve its context. Use final generated pre-action object/wrist poses for face, pivot and working-point offset checks: neither the initial table pose nor the preserved acquisition endpoint guarantees the generated turn-entry attitude. Inspect tn.brief(score)['turn_geometry'] on static refusal; keep required world face targets and tolerances fixed, revise declared carry/timing and recompute offsets within the same offline search budget. Reference poses are not observations or controller-success evidence.",
      "claim_kind": "geometry-derived strategy; execution conditional on attached measurements"
    },
    {
      "strategy_id": "acquire_before_reorientation",
      "revision": 1,
      "text": "Preserve a complete acquisition-to-hold reference before reorientation. Native tracking alone does not establish a usable grasp. Observe support separation, retained finger contact and relative-pose stability; if acquisition fails, later turn outcomes are unobserved.",
      "claim_kind": "measured controller behavior under cited conditions"
    }
  ],
  "recipes": [],
  "execution_evidence": "insufficient",
  "unsupported": [
    "no measured compatible recipe; execution_evidence: insufficient"
  ],
  "candidates": 31,
  "script_seconds": 48.77648541890085,
  "search_slot_wait_seconds": 0.0,
  "active_seconds": 48.77648541890085,
  "budget_overrun": 0.0,
  "stopping_reason": "search time reserve reached; remaining parameters untested",
  "coverage": [
    {
      "g": "g00.p-078",
      "along": 0.0,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.0,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.0,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": -0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": -0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": -0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": -0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": -0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": -0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": 0.0,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.0,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.0,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": 0.0,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.0,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.0,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": 0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.02,
      "side": -0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": 0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.02,
      "side": 0.0,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": 0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": 0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": 0.02,
      "side": 0.02,
      "raise_m": 0.0,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.015,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g01.p-078",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.015,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g02.p-076",
      "along": -0.02,
      "side": -0.02,
      "raise_m": 0.015,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    },
    {
      "g": "g00.p-078",
      "along": -0.02,
      "side": 0.0,
      "raise_m": 0.015,
      "height": 0.21,
      "tilt": 14.0,
      "speed": 0.12
    }
  ],
  "first_choice": null,
  "refusal_summaries": [
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.509504328837883e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.050321944411222244,
              -0.020730138563301116,
              0.09891470203623857
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043349402591e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.05032194441122228,
              -0.02073013856330109,
              0.09891470203623857
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.04493488032261e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.05050420471498513,
              -0.024512318608711826,
              0.09407046974929906
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934886272734e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.05050420471498508,
              -0.0245123186087118,
              0.09407046974929904
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018793682646e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.044169429093789105,
              -0.013006371820592506,
              0.1244393855157094
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018937746413e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.04416942909378904,
              -0.013006371820592538,
              0.12443938551570936
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043322659249e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.037520295478127214,
              -0.04502406960984624,
              0.09213807316197489
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043349230405e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.0375202954781272,
              -0.04502406960984621,
              0.09213807316197488
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880516478e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.03923676653910074,
              -0.04924114985181802,
              0.08622638010788125
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.0449348866946424e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.03923676653910069,
              -0.04924114985181799,
              0.08622638010788125
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018780036908e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.030122677643222365,
              -0.03631875344701861,
              0.11674382597855605
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701895371057e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.030122677643222268,
              -0.03631875344701864,
              0.11674382597855601
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043310638611e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.03796909728428765,
              -0.026617191375144768,
              0.08432875753308237
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338819079e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.03796909728428768,
              -0.02661719137514475,
              0.08432875753308233
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.0449348811659235e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.038350000860919775,
              -0.030480873155272273,
              0.07935137720598773
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934885985122e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.038350000860919733,
              -0.030480873155272255,
              0.07935137720598773
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701876978082e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.03330740674491686,
              -0.018366119028192476,
              0.10852431151766519
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701895046478e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.03330740674491677,
              -0.018366119028192494,
              0.10852431151766515
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043294207273e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.03841789909044829,
              -0.008210313140443517,
              0.07651944190418991
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043335514361e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.03841789909044833,
              -0.008210313140443503,
              0.07651944190418991
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934881761674e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.037463235182739245,
              -0.011720596458726674,
              0.07247637430409412
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.04493488597511e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.03746323518273921,
              -0.01172059645872667,
              0.07247637430409411
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.92770187950737e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.03649213584661094,
              -0.0004134846093660615,
              0.10030479705677413
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701894171567e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.036492135846610874,
              -0.00041348460936610053,
              0.10030479705677407
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043313857233e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.04987314260506161,
              -0.039137016798002314,
              0.10672401766513107
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043343991387e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.049873142605061635,
              -0.03913701679800229,
              0.10672401766513105
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.04493488237107e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.05139097039316565,
              -0.043272595305257386,
              0.10094547265119254
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.0449348860988916e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.051390970393165585,
              -0.043272595305257344,
              0.1009454726511925
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701879428446e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.04098469999209462,
              -0.03095900623941861,
              0.13265889997660038
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018946242326e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.040984699992094545,
              -0.03095900623941865,
              0.1326588999766003
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043306737855e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.05077074621738267,
              -0.0023232603285996386,
              0.09110538640734592
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043339077358e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.050770746217382694,
              -0.002323260328599641,
              0.09110538640734589
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934879761903e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.04961743903680417,
              -0.005752041912166089,
              0.08719546684740528
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934886942205e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.04961743903680411,
              -0.005752041912166085,
              0.08719546684740526
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701878356469e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.047354158195483206,
              0.004946262598233929,
              0.11621987105481851
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018938094174e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.04735415819548315,
              0.0049462625982338885,
              0.11621987105481847
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043304029176e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.06222598973199578,
              -0.0332499639861586,
              0.12130996216828743
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.509504335948893e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.0622259897319958,
              -0.03324996398615858,
              0.12130996216828739
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.0449348825449134e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.06354517424723079,
              -0.03730404075869683,
              0.11566456519450383
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934885395751e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.06354517424723072,
              -0.03730404075869678,
              0.11566456519450381
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018782680887e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.0518467223409669,
              -0.025599259031818616,
              0.14857397397464456
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701896429222e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.0518467223409668,
              -0.025599259031818644,
              0.1485739739746445
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043278881916e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.06267479153815642,
              -0.014843085751457397,
              0.11350064653939494
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043357946328e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.06267479153815646,
              -0.014843085751457374,
              0.11350064653939497
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880972055e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.06265840856905004,
              -0.018543764062151236,
              0.10878956229261022
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934885295627e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.06265840856904997,
              -0.018543764062151216,
              0.10878956229261019
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018817027077e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.055031451442661375,
              -0.007646624612992436,
              0.14035445951375375
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018938723933e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.05503145144266131,
              -0.007646624612992477,
              0.14035445951375367
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 712,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 712). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.5095043296212107e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.27282622234347537,
              -0.3329642910506264,
              1.1650256655045208
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 538,
            "max_axis_line_drift_mm": 1.509504329335957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.06312359334431707,
              0.003563792483243915,
              0.10569133091050234
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            343,
            643
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043338680957e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.0034998690926778125,
              -0.014904464197602607,
              0.2250942208510897
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 497,
            "max_axis_line_drift_mm": 1.5095043334752752e-05,
            "axis_line_drift_row": 424,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.06312359334431704,
              0.003563792483243936,
              0.10569133091050234
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            643,
            643
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 643,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 679,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 679). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.436338000413295e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934880881136e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.20790761043977485,
              0.9781484677943202,
              2.1745038992382337e-05
            ],
            "entry_axis_point_m": [
              -0.2720971482157601,
              -0.33323686269894914,
              1.1639776832089368
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.182619578303747e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.04493488103213e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579522,
              0.5060119108847716
            ],
            "entry_axis_point_m": [
              0.06177164289086952,
              0.0002165126343943568,
              0.10191455939071654
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.878014431320455e-05,
          "face_end_error_deg": 0.00010434217795987859,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434217795987859,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            310,
            610
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.9783130603797145e-06,
            "axis_direction_row": 464,
            "max_axis_line_drift_mm": 5.0449348864649494e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              -0.9999999997548756,
              4.171483953283938e-06,
              2.1745038992271315e-05
            ],
            "entry_axis_point_m": [
              0.003936636893718433,
              -0.013761540726891024,
              0.22408067926159328
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.122641877509565e-06,
            "axis_direction_row": 364,
            "max_axis_line_drift_mm": 5.044934887220307e-05,
            "axis_line_drift_row": 364,
            "entry_axis_direction": [
              0.0010052495931374417,
              0.8625259042579515,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.061771642890869456,
              0.0002165126343943672,
              0.10191455939071652
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.879245921017465e-05,
          "face_end_error_deg": 0.00010434567087737761,
          "face_retained_rows": [
            610,
            610
          ],
          "face_retained_max_error_deg": 0.00010434567087737761,
          "face_retained_worst_row": 610,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 619,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 619). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.7536104815230715e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018788423645e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.20791138030470785,
              0.9781476664395702,
              2.405440664138281e-05
            ],
            "entry_axis_point_m": [
              -0.2720022889649225,
              -0.3332354656592048,
              1.1637790458035733
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.927701878036246e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.181607880716189,
              0.7698090266557248,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.058216180544355706,
              0.010306009805833904,
              0.13213494505286275
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392151489219824,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            250,
            550
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 5.0509930079323e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018957271193e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              -0.999390815653212,
              0.03489981388765101,
              2.4054406641327297e-05
            ],
            "entry_axis_point_m": [
              0.004162036501807478,
              -0.010566016930782263,
              0.22388204239510595
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 5.263014220319208e-06,
            "axis_direction_row": 376,
            "max_axis_line_drift_mm": 1.9277018954036127e-05,
            "axis_line_drift_row": 376,
            "entry_axis_direction": [
              0.18160788071618916,
              0.7698090266557241,
              0.6118926704424071
            ],
            "entry_axis_point_m": [
              0.058216180544355636,
              0.010306009805833868,
              0.1321349450528627
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00023392463099968544,
          "face_end_error_deg": 0.0002549969052354817,
          "face_retained_rows": [
            550,
            550
          ],
          "face_retained_max_error_deg": 0.0002549969052354817,
          "face_retained_worst_row": 550,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 706,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 706). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            337,
            637
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 532,
            "max_axis_line_drift_mm": 4.976076411942407e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.2726891127852816,
              -0.333026814860038,
              1.1648217714687168
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 532,
            "max_axis_line_drift_mm": 4.976076411180995e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.03752029547812744,
              -0.04502406960984623,
              0.09213807316197503
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            637,
            637
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 637,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            337,
            637
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 491,
            "max_axis_line_drift_mm": 4.976076420314208e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.003589533286913832,
              -0.014783350243148797,
              0.22489032681528573
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 491,
            "max_axis_line_drift_mm": 4.9760764201143695e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.03752029547812745,
              -0.045024069609846215,
              0.09213807316197502
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            637,
            637
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 637,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 673,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 673). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            304,
            604
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.00455336570039e-06,
            "axis_direction_row": 445,
            "max_axis_line_drift_mm": 1.6380861794126796e-05,
            "axis_line_drift_row": 389,
            "entry_axis_direction": [
              -0.20790724664782406,
              0.9781485451059313,
              2.232645880984041e-05
            ],
            "entry_axis_point_m": [
              -0.27205297306323833,
              -0.3332404338669522,
              1.1639237885526255
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 3.91248236030638e-06,
            "axis_direction_row": 524,
            "max_axis_line_drift_mm": 1.6380861790614045e-05,
            "axis_line_drift_row": 389,
            "entry_axis_direction": [
              0.0010052495931372196,
              0.8625259042579521,
              0.5060119108847713
            ],
            "entry_axis_point_m": [
              0.03923676653910026,
              -0.049241149851817885,
              0.08622638010788129
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00013159197450336087,
          "face_end_error_deg": 0.00015208917742190372,
          "face_retained_rows": [
            604,
            604
          ],
          "face_retained_max_error_deg": 0.00015208917742190372,
          "face_retained_worst_row": 604,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            304,
            604
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.094554566467037e-06,
            "axis_direction_row": 414,
            "max_axis_line_drift_mm": 1.638086172964178e-05,
            "axis_line_drift_row": 389,
            "entry_axis_direction": [
              -0.9999999997404433,
              4.543400164949131e-06,
              2.2326458810006944e-05
            ],
            "entry_axis_point_m": [
              0.003949314553785374,
              -0.013719073395017546,
              0.2240267846052819
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.353408482428142e-06,
            "axis_direction_row": 414,
            "max_axis_line_drift_mm": 1.6380861717728744e-05,
            "axis_line_drift_row": 389,
            "entry_axis_direction": [
              0.0010052495931371919,
              0.862525904257952,
              0.5060119108847709
            ],
            "entry_axis_point_m": [
              0.0392367665391003,
              -0.049241149851817864,
              0.08622638010788124
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 0.00013159197450336087,
          "face_end_error_deg": 0.00015208678101476234,
          "face_retained_rows": [
            604,
            604
          ],
          "face_retained_max_error_deg": 0.00015208678101476234,
          "face_retained_worst_row": 604,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 614,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.1 mm (row 614). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            245,
            545
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 399,
            "max_axis_line_drift_mm": 2.1203009986682403e-05,
            "axis_line_drift_row": 399,
            "entry_axis_direction": [
              -0.20790836487231557,
              0.9781483074637799,
              2.0539291449239716e-05
            ],
            "entry_axis_point_m": [
              -0.2730467313704336,
              -0.33292953479886234,
              1.1653459939808557
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.353408482428142e-06,
            "axis_direction_row": 440,
            "max_axis_line_drift_mm": 2.1203009987162546e-05,
            "axis_line_drift_row": 399,
            "entry_axis_direction": [
              0.18160788071618883,
              0.7698090266557246,
              0.6118926704424072
            ],
            "entry_axis_point_m": [
              0.030122677643222448,
              -0.036318753447018765,
              0.1167438259785563
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.4787793334710982e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            545,
            545
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 545,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            245,
            545
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 440,
            "max_axis_line_drift_mm": 2.1203009988385888e-05,
            "axis_line_drift_row": 399,
            "entry_axis_direction": [
              -0.9993907081371429,
              0.03490289482660595,
              2.053929144896216e-05
            ],
            "entry_axis_point_m": [
              0.00361251960889529,
              -0.011505423559534631,
              0.22544899057238826
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.597711793052988e-06,
            "axis_direction_row": 483,
            "max_axis_line_drift_mm": 2.120300997022545e-05,
            "axis_line_drift_row": 399,
            "entry_axis_direction": [
              0.18160788071618933,
              0.7698090266557245,
              0.6118926704424069
            ],
            "entry_axis_point_m": [
              0.030122677643222524,
              -0.036318753447018765,
              0.11674382597855627
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.7075472925031877e-06,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            545,
            545
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 545,
          "world_from_plan_q": [
            0.7880107536067219,
            -0.0,
            -0.0,
            0.6156614753256583
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    },
    {
      "why": null,
      "reason": {
        "about": "plan",
        "kind": "keypoint_not_met",
        "row": 706,
        "says": "A KEYPOINT THAT IS NOT EXECUTED AS YOU WROTE IT: K3 is not reached in its turn: after the keypoint before it the thing's middle comes no nearer than 23.2 mm (row 706). The generator passes by a keypoint that lies in the last keypoint's own column (within 10 mm beside it) and less than 5 mm over the landing: it takes it for a part of the way down, so a down-up-down there becomes ONE descent"
      },
      "clear": "not asked: the arm cannot follow these rows (I = 0), so E is 0 whatever the clearance",
      "turn_geometry": {
        "status": "verified_reference",
        "kind": "axial_roll",
        "scene": {
          "ok": true,
          "errors": [],
          "rows": [
            337,
            637
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 532,
            "max_axis_line_drift_mm": 4.976076411942407e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              -0.20790836487231545,
              0.97814830746378,
              2.0539291449073183e-05
            ],
            "entry_axis_point_m": [
              -0.2726891127852816,
              -0.333026814860038,
              1.1648217714687168
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.26886823125797e-06,
            "axis_direction_row": 532,
            "max_axis_line_drift_mm": 4.9760764125443995e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              0.0355452744720105,
              0.8716821902235369,
              0.488780822772137
            ],
            "entry_axis_point_m": [
              0.03796909728428765,
              -0.026617191375144796,
              0.08432875753308249
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 1.2074182697257333e-06,
          "face_end_error_deg": 3.7215130446689415e-06,
          "face_retained_rows": [
            637,
            637
          ],
          "face_retained_max_error_deg": 3.7215130446689415e-06,
          "face_retained_worst_row": 637,
          "world_from_plan_q": [
            1.0,
            0.0,
            0.0,
            0.0
          ]
        },
        "bench": {
          "ok": true,
          "errors": [],
          "rows": [
            337,
            637
          ],
          "samples": 301,
          "world": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 491,
            "max_axis_line_drift_mm": 4.976076420314208e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              -0.9999999997832881,
              3.4002029801534822e-06,
              2.0539291449184205e-05
            ],
            "entry_axis_point_m": [
              0.003589533286913832,
              -0.014783350243148797,
              0.22489032681528573
            ]
          },
          "wrist_relative": {
            "max_axis_direction_deg": 4.517745487845102e-06,
            "axis_direction_row": 491,
            "max_axis_line_drift_mm": 4.976076421511705e-05,
            "axis_line_drift_row": 575,
            "entry_axis_direction": [
              0.03554527447201035,
              0.871682190223537,
              0.48878082277213697
            ],
            "entry_axis_point_m": [
              0.03796909728428761,
              -0.026617191375144796,
              0.08432875753308249
            ]
          },
          "declared_axis_error_deg": 0.0,
          "face_start_error_deg": 8.537736462515939e-07,
          "face_end_error_deg": 3.91248236030638e-06,
          "face_retained_rows": [
            637,
            637
          ],
          "face_retained_max_error_deg": 3.91248236030638e-06,
          "face_retained_worst_row": 637,
          "world_from_plan_q": [
            0.7771459614569709,
            -0.0,
            -0.0,
            0.6293203910498374
          ]
        },
        "is": "Explicit geometry checked on final dense mesh-object/S0-wrist references; native same-run turn, contact and tracking admission still required."
      }
    }
  ],
  "unresolved": [
    "F remains null and no native success is claimed.",
    "Offline C/IK is geometric admission only; acquisition, claw engagement, loaded turn, nail extraction and stable exit are unknown.",
    "Untested acquisition/path bounds remain unresolved when the time reserve ends.",
    "No rehearsal, policy session, historical task output or judged-side data was read."
  ]
}
```

Interpretation and coverage limits

Abstention: write_chosen retained an empty choice. All 31 logged candidates were gated by plan/keypoint_not_met at K3 (23.1–23.2 mm minimum miss); this is a generated-path rejection, not an independently established arm-reach failure. C stayed unavailable, the order was zero, and current-runtime F remains unknown. No bundle is authorized for native execution.

The search tested three available recording/heading choices and independent along/side shifts at zero persistent raise, followed by four samples at a 15 mm raise. It did not reach the queued carry-height/work-tilt alternatives. Acquisition-offset changes did not address the common K3 failure; the bounded search therefore leaves relevant path construction coverage unresolved and supplies no general infeasibility claim. The physical handle pivot was preserved rather than replaced with the bounding-box middle to silence that refusal.

The 48.7765-second complete script run used the declared reserve for candidate finishing and artifact writing; the total 60-second active-search and 64-candidate limits were not exceeded. No candidate rehearsal or native policy execution occurred. No forbidden task data was opened; benchmark path names appearing inside the approved observation provenance were not followed.

Skipped: native acquisition, claw engagement, loaded rocking, extraction, return-stroke retention and stable set-down remain unmeasured. Risk: no selected reference is available, and the untested path variants might change the geometric result.
