# Mesh-pose producer correction

The saved LOOK combines a runtime camera observation with a separately generated mesh pose. Its camera run-folder path does not establish the runtime origin of `objects[n].mesh.pose`.

`loop/gt_look.py:101-110` loads the task scene XML directly with `mujoco.MjModel.from_xml_path`, creates fresh data, and steps that independent model for 0.5 seconds. Lines 116-125 derive mesh pose/middle from that model. Lines 129-137 match the generated meshes to numbered camera objects by nearest middle within 40 mm and attach those independent poses. Lines 138-139 label the source as the task simulation model settled for 0.5 s and rewrite LOOK.

This producer does not take the pose from the camera session's public record or apply the selected frozen runtime's startup/hand/contact configuration. A newly remade LOOK can therefore have a current-runtime camera receipt while its mesh pose remains an independently settled geometry source. Do not certify that pose merely by adding the camera's runtime label.

This is a source-level provenance distinction, not proof that this difference caused t27 drift. Existing pre-S0 drift evidence remains separate. Migration needs an exactly bound current-runtime public pose at the observation boundary, or an explicit unresolved status. No task motion or collision threshold is changed.
