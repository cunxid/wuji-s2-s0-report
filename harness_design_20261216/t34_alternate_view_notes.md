# t34 — secondary recorded-motion view

`recorded_motion_alternate_view.mp4` shows the recorded hand and pin from a wider elevated camera. This is a second presentation of the original 340-tick motion, not a new attempt or a simulation. The original run and MP4 were not modified.

Every frame is labeled **RECORDED MOTION / alternate camera / no simulation steps** and **Current scene appearance; hook appearance not replayed**. Scene appearance comes from the present allowed `scene.xml`; no task snapshot, metadata, verdict, mechanism, or hook channels were read. This redraw cannot establish appearance-dependent task effects. Recorded joint coordinates drive the model without physics stepping; recorded body poses supply mocap bodies and validate kinematics. No pose was corrected or staged.

Validation: exact joint names, body names, qpos dimension and joint addresses match. Maximum public-body position discrepancy across rendered frames is 7.067350137382067e-08 m. The right hand uses the pinned covered-hand source identity `958b0a62f80feef72cd92d23dc86ab1e95ce99e82aa54c9d54b5d8960f26683d`. CPU renderer: llvmpipe (LLVM 20.1.2, 256 bits). 640×480, 85 frames, stride 4, 12.5 fps, 6.8 seconds. Displayed seconds are relative to the first recorded frame.

The first software-render setup selected the wrong EGL device and failed before producing frames; OSMesa was unavailable. Explicit software EGL device 1 rendered successfully. No physics steps occurred in any process. Resource admission recorded ~4.02 GiB disk and ~43 GiB available RAM; the MP4 is 602,996 bytes. The complete output folder is below 50 MiB.

Original MP4 SHA256: `e96f4eac6f2e3caab8821b15e25a129393a2bc898f2a3806288412c6607b632b` (verified unchanged after rendering).
Record SHA256: `19ed6940dda5831bc5f4bc382267065304665d17c7d030598ce080dd6bc0186c`.
Alternate MP4 SHA256: `dd2f8ea1f7ed26c2a89998f515fc5ed0f4a3b9b32506943225f432d207ab76f1`.

See `receipt.json` for camera, exact inputs, frame indices and hashes. The three PNGs are frames 1, 169 and 337 of the same record. No task-planning or grasp-success conclusion is supplied.
