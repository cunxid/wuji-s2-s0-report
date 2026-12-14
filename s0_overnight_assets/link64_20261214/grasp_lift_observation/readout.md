# r16 lift observation diagnostic: more visibility, hold still unknown

`r16_grasp_lift_observe_pa04_01` ran exactly once and exited0 after479ticks (grasp310 +lift169). Original grasp remained ok=true/verified=null, held=unknown/maybe, with2.2013% old-place visibility,263 fresh hand points and grip load. No hold/set-down followed.

The one public default0.15m lift reached its pose goal at0.189649mm /0.012036deg error. It was planned_as=free and fell_back_to_free=true, so the actual motion is not claimed to be a straight vertical line. The hand was treated as loaded; escaped_from_touch=false explicitly and escape_details empty. Lift verification was a pose result, not a grasp certificate.

Both final evidence records use tick479. Of318 original points,93.081761% were visible:79.245283% seen through,13.836478% still surface,6.918239% hidden by robot. Hand-volume visibility was57.6%, but points_in_hand_volume and points_in_hand were0. estimate_in_hand returned source=carried,point_count=0,held=unknown/belief=maybe,grip_loaded=true/grip_kept=true;780 points near the palm do not count as points in the hand volume. The API says a load-bearing closed grip with no observed object remains unknown. No current hold/loss or original-grasp effect is certified.

Backend independently qualified:479 recorded ticks,0policy-driven ticks; five policy counters0at start/end, no engine or binding; actual21covers,train+step/table at.005s×4; covered model SHA ab16a255f6cd69b68b2d34674b19f0a921a2bd39ce47254ce2c03362f6a6221f and frozen r16 imported sources match. No driver/cleanup/record error.

58 installed focused tests passed before launch. Exact approved manifest/base/candidate checks and archived originals are recorded in installed.json. Driver SHA4fe33ab6b5733ebdf66dc80ade43e30302940a3b60bd265b13e3ab6835364640; profile SHA7741ed9f5ad8e1a69d1fab9ed837691c3d697f50533924d32d32b3854dbc1b94. Raw qualification SHA9b75db5d362449f11e0c996226d4d4cd494ffd39a99072c039d74e4354f4bf6c.

No further motion/trial, threshold/source/frozen change, task-pass claim or publication. STATUS files left for root.
