# Independent development outcome review

**The public physical record refutes completion: acquisition/retention failed before the turn; the block remained on the table and never reached the sorter.** This is a development diagnostic, not a counted verifier certificate. It agrees with the supplied automated FAIL, but derives the physical finding independently.

Record: `20261215T120406Z-4bd80024/record.npz`, SHA256 `77a2ce33154ceff61a4fd9b52ace1c84471bab2c7dfa6de572489b4c02841226`, verified size 2,106,852 bytes, 1,349 recorded ticks. Only the explicitly authorized public pose, joint-layout, contact and `ref_palm` arrays were loaded individually. No meta, task/private/evaluation/outcome/raw-result fields, model, implementation, historical evidence or additional execution was accessed.

## Timeline and first deviation

Public `ref_palm` best matches the frozen 919-row scene reference at native offset **220**: mean position difference 0.194 mm, maximum 0.495 mm, maximum quaternion angle difference 0.032 degrees. Neighbor offsets 219 and 221 have mean differences 1.122 and 1.009 mm. Native row = scene row + 220 is therefore the supported alignment, with a small nonzero reference residual. Reference and native frame indices are kept distinct.

The first material-middle error above 5 mm is **native 264 / scene 44**, in the reference contact phase (5.617 mm); error exceeds 10 mm at native 267 / scene 47 and 20 mm at native 268 / scene 48. The first orientation mismatch above 5 degrees is native 265 / scene 45. This locates the first substantial discrepancy during acquisition, before the turn.

## Acquisition and contact

- Finger/object contact events occur at native ticks 254–271. Positive contact stops at 271 / scene 51. The nominal loaded interval, native 268–806, has positive finger/hand contact on only **4 of 539 ticks**; the remaining 535 ticks have none. These are sampled contact-log facts, not proof about every substep or a frictional grasp.
- Whole-mesh bottom reaches at most **0.893238 m** at native 268, only **3.238 mm above the observed 0.890 m table**. Table contact is recorded on 1,348/1,349 ticks; the sole missing tick is 268. There is a brief small separation, not sustained acquisition or carrying.
- During the contact transient the prism tilts as much as 16.234 degrees. The terminal horizontal displacement from its starting middle is 40.919 mm. These observations establish motion during the attempted grasp; they do not identify a unique controller, contact or calibration cause.

## Requested in-finger turn

The frozen turn window maps to native **374–574** including its preceding entry row. There is **no positive hand/object contact on any of these 201 ticks**. Actual palm-relative twist about the initial prism-normal axis is **-0.01252 degrees**, versus the requested -60 degrees; its range is -0.01581 to +0.01064 degrees. Maximum relative swing is 0.1101 degrees and palm-relative axis drift is 0.1101 degrees. Actual palm rotation excursion is 0.0350 degrees, and the object's total world rotation between turn endpoints is 0.1045 degrees.

Palm-relative middle displacement during this stationary window is only 0.305 mm. That small value does **not** show retention: the object is table-supported, and recorded finger contact is absent. The commanded still wrist was approximately still, but the required in-finger object turn was not delivered.

## Terminal effect and rest

At final native row 1348, actual material middle is **[-0.3960886, -0.4105880, 0.9112348] m**, missing the release-target XY by **145.560 mm**. It never approaches closer than 144.015 mm. The final base face is 66.117 degrees from desired world -y. Whole-mesh bounds are:

- x: -0.416675 to -0.364983 m
- y: -0.443486 to -0.395908 m
- z: **0.889993 to 0.932479 m**

The block is wholly outside the sorter's public outer bounds along y, separated by at least 50.773 mm. There are **no block/sorter contact events**. Being below lid height is irrelevant here: it remains outside on the table, rather than having passed through the hole.

Over the final 50 rows, middle position spans only [0.000791, 0.001110, 0.000649] mm and rotation excursion is 0.00152 degrees, consistent with a nearly stationary table rest. The separately named `xpos_settled` snapshot matches the initial snapshot and was not treated as terminal evidence.

## Limits

The public data establish failure of acquisition, in-finger turn, transport and posting. They do not establish the unique root cause of the acquisition deviation. Exact aperture clearance remains unknown, but it cannot explain this particular outcome as an encountered aperture failure: the block never reached it. No full hand penetration/solidity certificate, C/IK recomputation or new native test was attempted. Frozen references and live artifacts were untouched.
