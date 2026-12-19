/* Saved transforms and explicitly labeled plan illustrations. Rendering follows trajectory_viewer.js. */
(async function(){
'use strict';
  function mul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    return o;
  }
  var I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
  function rotOfQuat(q) {
    var w = q[0], x = q[1], y = q[2], z = q[3], n = Math.sqrt(w * w + x * x + y * y + z * z) || 1;
    w /= n; x /= n; y /= n; z /= n;
    return [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]];
  }
  function mm(A, B) {
    var o = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) o[i][j] = A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j];
    return o;
  }
  function axisAngle(a, t) {
    var x = a[0], y = a[1], z = a[2], c = Math.cos(t), s = Math.sin(t), C = 1 - c;
    return [[c + x * x * C, x * y * C - z * s, x * z * C + y * s], [y * x * C + z * s, c + y * y * C, y * z * C - x * s], [z * x * C - y * s, z * y * C + x * s, c + z * z * C]];
  }
  function matOf(R, p, s) {
    s = s || [1, 1, 1];
    return new Float32Array([R[0][0] * s[0], R[1][0] * s[0], R[2][0] * s[0], 0, R[0][1] * s[1], R[1][1] * s[1], R[2][1] * s[1], 0,
                             R[0][2] * s[2], R[1][2] * s[2], R[2][2] * s[2], 0, p[0], p[1], p[2], 1]);
  }
  function apply(R, p, v) {
    return [p[0] + R[0][0] * v[0] + R[0][1] * v[1] + R[0][2] * v[2], p[1] + R[1][0] * v[0] + R[1][1] * v[1] + R[1][2] * v[2], p[2] + R[2][0] * v[0] + R[2][1] * v[1] + R[2][2] * v[2]];
  }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function norm(a) { var n = Math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]) || 1; return [a[0] / n, a[1] / n, a[2] / n]; }
  function perspective(fovy, aspect, near, far) {
    var f = 1 / Math.tan(fovy / 2), o = new Float32Array(16);
    o[0] = f / aspect; o[5] = f; o[10] = (far + near) / (near - far); o[11] = -1; o[14] = 2 * far * near / (near - far);
    return o;
  }
  function lookAt(eye, target, up) {
    var z = norm(sub(eye, target)), x = norm(cross(up, z)), y = cross(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0,
                             -(x[0] * eye[0] + x[1] * eye[1] + x[2] * eye[2]), -(y[0] * eye[0] + y[1] * eye[1] + y[2] * eye[2]), -(z[0] * eye[0] + z[1] * eye[1] + z[2] * eye[2]), 1]);
  }
  const $=id=>document.getElementById(id), canvas=$('view');
  try {
    if(!window.DecompressionStream)throw Error('This browser cannot unpack the retained motion assets. Open in a current Chrome, Edge, Firefox or Safari, or use the native video on the task page.');
    const revision=new URLSearchParams(location.search).get('v');
    function versioned(url){if(!revision||url.startsWith('meshes/'))return url;const u=new URL(url,location.href);u.searchParams.set('v',revision);return u.href;}
    async function unpack(url){const response=await fetch(versioned(url));if(!response.ok)throw Error('Motion asset unavailable ('+response.status+'): '+url);return new Response(response.body.pipeThrough(new DecompressionStream('gzip')));}
    const file=new URLSearchParams(location.search).get('data');
    if(!file || !/^t\d{2}_[a-z][a-z0-9]*(?:_[a-z0-9]+)*\.json\.gz$/.test(file))throw Error('Choose a retained task record from the task page.');
    const response=await unpack(file);const D=await response.json();
    const keypointMode=new URLSearchParams(location.search).get('mode')==='keypoints';
    let inspection={kind:'saved_reference_samples',prefix:'S',count:D.source_rows.length,basis:['Inspection classification unavailable; these rows are not asserted to be original planner keypoints.']};
    try{const r=await fetch(versioned('inspection_metadata.json'));if(r.ok)inspection=(await r.json()).payloads[file]||inspection;}catch(_){}
    const stagedPlan=Boolean(D.full_plan||D.partial_plan||D.saved_complete_reference||D.saved_intent_chain);
    if(stagedPlan&&(!Array.isArray(D.keypoint_rows)||!D.keypoint_rows.length||D.keypoint_rows.some(r=>!Number.isInteger(r)||r<0||r>=D.source_rows.length)||!D.stages?.length||D.stages.some(s=>!Number.isInteger(s.start_row)||!Number.isInteger(s.end_row)||s.start_row<0||s.end_row<s.start_row||s.end_row>=D.source_rows.length)||D.times_s?.length!==D.source_rows.length||D.times_s.some((t,i)=>!Number.isFinite(t)||(i&&t<D.times_s[i-1]))))throw Error('Incomplete full-plan timing or stage metadata.');
    const timedPlayback=stagedPlan||Boolean(D.complete_record&&D.times_s?.length===D.source_rows.length);
    const pointRows=stagedPlan?D.keypoint_rows:Array.from({length:inspection.count},(_,i)=>i);
    const modeURL=new URL(location.href);if(keypointMode)modeURL.searchParams.delete('mode');else modeURL.searchParams.set('mode','keypoints');$('mode-link').href=modeURL.href;$('mode-link').textContent=keypointMode?'轨迹查看':'关键点 / 保存样本检查';
    const labels={full_plan_illustration:'P · 完整任务计划锚点（运动学演示）',explicit_keypoints:'K · 保存的规划关键点',dense_saved_samples:'S · 密集参考的保存样本（不是原始规划关键点）',saved_reference_samples:'S · 保存参考样本（关键点 / 密集属性未确认）',independent_queries:'Q · 独立静态请求（不是轨迹）',static_targets:'Q · 未绑定的静态目标',object_only:'没有保存关键点或腕部目标',recorded_samples:'R · 实际记录帧（不是规划关键点）'};
    let selectedPoint=0,selectedObject=0;
    function pointName(i){if(stagedPlan){const k=pointRows.indexOf(i);return k<0?(D.full_plan?'预览行 ':'保存行 ')+i:(D.saved_intent_chain?'K':D.full_plan?'P':'S')+(k+1);}return (inspection.prefix||'S')+(i+1);}
    function poseValues(values,r){return values&&values.length>=r*7+7?values.slice(r*7,r*7+7):null;}
    function addPoseRow(name,p){const tr=document.createElement('tr');for(const value of [name,p?p.slice(0,3).map(String).join(', '):'null · 未保存',p&&p.length===7?p.slice(3).map(String).join(', '):'null · 未保存']){const td=document.createElement('td');td.textContent=value;tr.appendChild(td);}$('pose-values').appendChild(tr);}
    function updateInspection(r){if(!keypointMode)return;$('pose-values').replaceChildren();const object=D.objects[selectedObject];
      if(D.static_preview){if(object)addPoseRow('物体初始位置（非目标）',poseValues(object.poses,0));const m=(D.markers||[])[selectedPoint];addPoseRow(m?pointName(selectedPoint)+' 保存请求目标':'腕部目标',m?(m.pose||m.point):null);addPoseRow('腕部解 / 轨迹',null);$('point-context').textContent=D.public_geometry_only?'仅显示当前公开静态几何；没有腕部目标、规划关键点或动作轨迹。':m?(m.label+' · '+m.source_path+m.source_pointer):'没有数值目标；只保留物体 ID 与抓取参数。';}
      else{if(object)addPoseRow(object.name+(D.full_plan?' · 计划物体姿态':' · 保存物体姿态'),poseValues(object.poses,r));else addPoseRow('物体参考',null);addPoseRow(D.full_plan?'计划腕部 / palm 姿态':'保存腕部 / palm 姿态',poseValues(D.wrist,r));const provenance=D.row_metadata?.[r];$('point-context').textContent=pointName(r)+' · '+(D.full_plan?'预览行 ':'source row ')+D.source_rows[r]+(D.times_s?' · t = '+D.times_s[r]+' s':' · 时间未保存')+' · '+(provenance?provenance.skill+' · '+provenance.provenance+' · '+(provenance.source_path||D.source.path)+(provenance.source_pointer||''):(D.phase||'')+' · '+D.source.path);selectedPoint=r;}
      $('point-select').value=selectedPoint;for(const b of $('point-buttons').children)b.setAttribute('aria-pressed',String(Number(b.dataset.point)===selectedPoint));
    }
    if(keypointMode){$('inspection').hidden=false;$('inspection-title').textContent=labels[inspection.kind]||labels.saved_reference_samples;$('inspection-help').textContent=inspection.basis.join(' ')+(D.full_plan?' 普通技能补出名义路径与估计时间；S0 区间保留原始参考。':' 坐标来自保存值；未生成中间姿态。');
      for(const i of pointRows){const option=document.createElement('option');option.value=i;option.textContent=pointName(i)+(D.static_preview?' · 独立请求':' · row '+D.source_rows[i]+(D.times_s?' · '+D.times_s[i].toFixed(2)+' s':''));$('point-select').appendChild(option);if(pointRows.length<=48){const button=document.createElement('button');button.textContent=pointName(i);button.dataset.point=i;button.onclick=()=>choosePoint(i);$('point-buttons').appendChild(button);}}
      if(!pointRows.length)$('point-select-label').hidden=true;
      D.objects.forEach((o,i)=>{const option=document.createElement('option');option.value=i;option.textContent=o.name;$('object-select').appendChild(option);});$('object-select-label').hidden=D.objects.length<2;$('object-select').onchange=()=>{selectedObject=+$('object-select').value;updateInspection(row);dirty=true;};$('point-select').onchange=()=>choosePoint(+$('point-select').value);
    }
    function choosePoint(i){selectedPoint=i;playing=false;$('play').textContent='Play';if(!D.static_preview)setRow(i);else{updateInspection(row);dirty=true;}}
    if(stagedPlan){$('stage-panel').hidden=false;for(const [i,s] of D.stages.entries()){const option=document.createElement('option');option.value=s.start_row;option.textContent=(i+1)+'. '+s.label;$('stage-select').appendChild(option);}$('stage-select').onchange=()=>choosePoint(+$('stage-select').value);}
    $('title').textContent=D.task.toUpperCase()+' · '+D.kind+(D.kind==='planned'?' planned reference':' executed motion');
    if(D.kind==='planned')$('note').textContent='Orange: saved wrist axes and path · Blue: saved object path · Drag: orbit · Shift-drag: pan · Scroll: zoom. Playback advances only saved reference rows; this is not a native execution video.';
    if(D.static_only)$('note').textContent='Two saved static object targets only. No connecting path, timing, wrist binding or execution was generated. Use the slider to inspect each target.';
    if(D.wrist_only)$('note').textContent='Orange: saved wrist/palm plan and orientation axes. Object reference and finger poses were not retained in this archive. No object motion is invented.';
    if(D.static_preview){$('note').textContent='Static preview: all labeled target markers are independent saved requests. The object remains at its saved initial pose. No grasp alternatives, wrist solution or hand path is animated.';$('play').disabled=true;$('scrub').disabled=true;}
    if(D.object_only_request){$('title').textContent=D.task.toUpperCase()+' · 保存的抓取输入 · 物体位置（无腕部目标）';$('note').textContent='仅保存物体 ID 与抓取参数，未保存数值腕部目标或目标轨迹。画面显示保存的物体初始位置，不代表计划动作或执行。';}
    if(D.full_plan){$('title').textContent=D.task.toUpperCase()+' · 完整任务计划 · 运动学演示';$('note').textContent='橙色：计划手腕；蓝色：计划物体。普通技能采用假定的稳定抓握、插值和估计时间；S0 区间使用保存参考。物体效果未模拟，'+(D.finger_reference_source?'手指参考另存，未绘制。':'手指姿态未保存。')+'按估计时序播放；可选择阶段跳转。';}
    if(D.complete_record){$('title').textContent=D.task.toUpperCase()+' · 完整实际记录 · '+D.source_rows.length+' 行';$('note').textContent='逐行回放原始记录中的物体、手掌和手指姿态，不补帧。按公开执行收据绑定的时间播放；policy_drove 标记说明策略参与控制，不代表物理任务已成功。';}
    if(D.saved_complete_reference){$('title').textContent=D.task.toUpperCase()+' · 完整任务 · 保存的配对参考';$('note').textContent='橙色：保存的腕部参考；蓝色：保存的物体参考。按保存的时间播放完整参考，可选择阶段跳转。各阶段的腕部路径与手指控制分别标明；物体效果和手指姿态未模拟。真实结果见实际3D和原始视频。';}
    $('source').textContent=D.attempt_id+' · '+D.source_frame_count.toLocaleString()+(D.kind==='planned'?' saved reference rows · ':' recorded frames · ')+D.source_rows.length+' displayed frames';
    if(D.public_geometry_only){$('title').textContent=D.task.toUpperCase()+' · '+D.phase;$('note').textContent='本视图仅含公开静态几何，不含抓取参数、腕部目标、运动计划或执行。历史旧形状另列，不用于当前形状。';$('source').textContent=D.attempt_id+' · 公开几何快照 · 1 个静态画面';}
    if(D.full_plan)$('source').textContent=D.attempt_id+' · '+D.stages.length+' 个阶段 · '+pointRows.length+' 个计划锚点 · '+D.source_rows.length+' 行运动学预览';
    if(D.saved_complete_reference)$('source').textContent=D.attempt_id+' · '+D.stages.length+' 个保存阶段 · '+pointRows.length+' 个密集参考边界样本 · '+D.source_rows.length+' 行完整参考';
    if(D.saved_intent_chain){$('title').textContent=D.task.toUpperCase()+' · 保存的物体意图锚点 · 非可执行轨迹';$('note').textContent='逐个检查保存的物体目标与阶段。只有 tick-zero 腕部是观测值，其余腕部均不可用；不插值、不连路径、不播放。时间只是意图估计，未生成普通或 S0 轨迹。';$('source').textContent=D.attempt_id+' · '+D.stages.length+' 个意图阶段 · '+pointRows.length+' 个保存锚点 · 0 行可执行 S0 参考';$('play').disabled=true;$('mode-link').textContent=keypointMode?'隐藏数值检查':'查看保存锚点数值';if(keypointMode)$('inspection-title').textContent='K · 保存的物体意图锚点（腕部不可用）';}
    if(D.partial_plan){$('title').textContent=D.task.toUpperCase()+' · 部分诊断计划（非完整任务）';$('note').textContent='仅显示已绑定的诊断阶段；普通技能为运动学示意，S0 保留全部保存参考。没有补造剩余任务或实际执行。';$('source').textContent=D.attempt_id+' · '+D.stages.length+' 个诊断阶段 · '+D.source_rows.length+' 行计划预览';if(keypointMode){$('inspection-title').textContent='部分诊断计划边界锚点';$('inspection-help').textContent='普通段为插值示意，S0 区间保留原始参考；锚点是阶段边界。';}}
    if(D.header_title)$('title').textContent=D.header_title;if(D.header_note)$('note').textContent=D.header_note;
    D.limitations.concat(['Source SHA-256: '+D.source.sha256,'Pose source: '+D.source.path,'Source channels: '+D.channels_read.join(', '),'Materials are solid source colors; textures and background furnishings are omitted.']).forEach(t=>{const li=document.createElement('li');li.textContent=t;$('limits').appendChild(li);});
    const gl=canvas.getContext('webgl',{antialias:true,alpha:false});if(!gl)throw Error('WebGL unavailable in this browser. The native video remains available on the task page.');
    function program(vs,fs){const p=gl.createProgram();for(const [type,source] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]]){const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));gl.attachShader(p,s);}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));return p;}
    const program0=program('attribute vec3 aPos;attribute vec3 aNor;uniform mat4 uVP;uniform mat4 uM;varying vec3 vN;void main(){vN=mat3(uM)*aNor;gl_Position=uVP*uM*vec4(aPos,1.0);}', 'precision mediump float;uniform vec3 uColor;varying vec3 vN;void main(){float light=.45+.55*abs(dot(normalize(vN),normalize(vec3(.4,.3,.85))));gl_FragColor=vec4(uColor*light,1.0);}');
    const L={pos:gl.getAttribLocation(program0,'aPos'),nor:gl.getAttribLocation(program0,'aNor'),vp:gl.getUniformLocation(program0,'uVP'),m:gl.getUniformLocation(program0,'uM'),color:gl.getUniformLocation(program0,'uColor')};
    const lineProgram=program('attribute vec3 aPos;uniform mat4 uVP;void main(){gl_Position=uVP*vec4(aPos,1.0);}', 'precision mediump float;uniform vec3 uColor;void main(){gl_FragColor=vec4(uColor,1.0);}');
    const N={pos:gl.getAttribLocation(lineProgram,'aPos'),vp:gl.getUniformLocation(lineProgram,'uVP'),color:gl.getUniformLocation(lineProgram,'uColor')};
    const assets=new Map();
    async function asset(url){if(assets.has(url))return assets.get(url);const promise=(async()=>{const r=await unpack(url);const ab=await r.arrayBuffer(),hd=new Uint32Array(ab,0,2),v=new Float32Array(ab,8,hd[0]*3),f=new Uint32Array(ab,8+hd[0]*12,hd[1]*3),out=new Float32Array(f.length*6);for(let t=0;t<f.length;t+=3){const a=Array.from(v.subarray(f[t]*3,f[t]*3+3)),b=Array.from(v.subarray(f[t+1]*3,f[t+1]*3+3)),c=Array.from(v.subarray(f[t+2]*3,f[t+2]*3+3)),n=norm(cross(sub(b,a),sub(c,a)));for(let k=0;k<3;k++){out.set(v.subarray(f[t+k]*3,f[t+k]*3+3),(t+k)*6);out.set(n,(t+k)*6+3);}}const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,out,gl.STATIC_DRAW);return {buf,count:f.length};})();assets.set(url,promise);return promise;}
    await Promise.all(D.objects.flatMap(o=>o.parts.map(async p=>p.geometry=await asset(p.mesh.url))));
    function line(values){const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(values),gl.STATIC_DRAW);return {buf,count:values.length/3};}
    function positions(values){const a=[];for(let i=0;i<values.length;i+=7)a.push(...values.slice(i,i+3));return a;}
    for(const o of D.objects){if(o.trail){const p=positions(o.poses);let d=0;for(let i=3;i<p.length;i+=3)d=Math.max(d,Math.hypot(p[i]-p[0],p[i+1]-p[1],p[i+2]-p[2]));if(d>.003)o.line=line(p);}}
    const markerLabels=(D.markers||[]).map((marker,i)=>{const el=document.createElement('span');el.textContent='Q'+(i+1);el.title=marker.label+' · '+marker.source_pointer;el.style.cssText='position:absolute;pointer-events:none;background:#923b12;color:white;padding:2px 4px;border-radius:3px;font:11px system-ui';document.body.appendChild(el);const li=document.createElement('li');li.textContent='Q'+(i+1)+'. '+marker.label+' — '+marker.source_path+marker.source_pointer;$('limits').appendChild(li);return el;});
    const markerLines=(D.markers||[]).map(marker=>{const P=marker.pose?{p:marker.pose.slice(0,3),R:rotOfQuat(marker.pose.slice(3))}:{p:marker.point,R:I3};return [0,1,2].map(a=>{const length=marker.pose?.035:.012,start=P.p.map((v,i)=>v-(marker.pose?0:P.R[i][a]*length)),end=P.p.map((v,i)=>v+P.R[i][a]*length);return line(start.concat(end));});});
    const wristLine=D.wrist.length?line(positions(D.wrist)):null;
    const savedMarkers=[];
    if(keypointMode&&(stagedPlan||['explicit_keypoints','static_targets'].includes(inspection.kind))&&pointRows.length<=48){for(const r of pointRows){const o=D.objects[0],p=o?poseValues(o.poses,r):null,w=poseValues(D.wrist,r);for(const [name,values,color] of [['',p,'#167f91'],['W',w,'#a44a12']]){if(!values)continue;const el=document.createElement('span');el.className='point-label';el.style.background=color;el.textContent=pointName(r)+name;el.title='source row '+D.source_rows[r];document.body.appendChild(el);const R=rotOfQuat(values.slice(3));savedMarkers.push({r,p:values.slice(0,3),el,color:name?[.9,.4,.07]:[.08,.61,.69],axes:[0,1,2].map(a=>line(values.slice(0,3).concat(values.slice(0,3).map((v,i)=>v+R[i][a]*.02))))});}}}
    function pose(a,i){const o=i*7;return {p:a.slice(o,o+3),R:rotOfQuat(a.slice(o+3,o+7))};}
    const centers=D.objects.filter(o=>o.trail||D.static_preview).map(o=>o.poses.slice(0,3)).filter(p=>p[2]>.6&&p[2]<1.7);
    if(D.static_preview)for(const marker of D.markers||[])centers.push(marker.point);
    if(D.wrist.length)centers.push(D.wrist.slice(0,3));
    if(stagedPlan||D.complete_record){for(const values of [D.wrist,...D.objects.filter(o=>o.camera_focus!==false).map(o=>o.poses)])for(let r=0;r<D.source_rows.length&&r*7+7<=values.length;r+=Math.max(1,Math.floor(D.source_rows.length/100)))centers.push(values.slice(r*7,r*7+3));}
    const target=centers.length?[0,1,2].map(i=>stagedPlan||D.complete_record?(Math.min(...centers.map(p=>p[i]))+Math.max(...centers.map(p=>p[i])))/2:centers.reduce((s,p)=>s+p[i],0)/centers.length):[-.4,-.3,1];
    const home={target,az:1.05,el:.45,dist:D.static_preview||stagedPlan||D.complete_record?Math.max(.7,...centers.map(p=>Math.hypot(...p.map((v,i)=>v-target[i]))*3.5)):1.05};let cam=JSON.parse(JSON.stringify(home)),row=0,dirty=true,playing=false,last=null,playbackTime=0;
    $('scrub').max=D.source_rows.length-1;
    function setRow(r){row=Math.max(0,Math.min(D.source_rows.length-1,r));$('scrub').value=row;const stage=stagedPlan?D.stages.find(s=>s.start_row<=row&&s.end_row>=row):null;if(stage){$('stage-select').value=stage.start_row;$('stage-detail').textContent=stage.skill+' · '+stage.controller+' · '+stage.provenance;}$('readout').textContent=D.public_geometry_only?'静态公开几何 · '+D.phase:D.static_preview?'Static · '+(D.markers||[]).length+' saved target markers':(D.full_plan?'预览行 ':D.kind==='planned'?'Saved row ':'记录行 ')+D.source_rows[row]+(D.times_s?' · '+D.times_s[row].toFixed(2)+' s':'')+' · '+(stage?stage.label:D.kind==='planned'?D.phase:'raw joint control');canvas.dataset.sourceRow=D.source_rows[row];updateInspection(row);dirty=true;}
    function draw(){const ratio=Math.min(devicePixelRatio||1,2),w=Math.round(canvas.clientWidth*ratio),h=Math.round(canvas.clientHeight*ratio);if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}const eye=[cam.target[0]+cam.dist*Math.cos(cam.el)*Math.cos(cam.az),cam.target[1]+cam.dist*Math.cos(cam.el)*Math.sin(cam.az),cam.target[2]+cam.dist*Math.sin(cam.el)];const vp=mul(perspective(.70,w/h,.01,20),lookAt(eye,cam.target,[0,0,1]));gl.viewport(0,0,w,h);gl.clearColor(.93,.95,.97,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.useProgram(program0);gl.uniformMatrix4fv(L.vp,false,vp);gl.enableVertexAttribArray(L.pos);gl.enableVertexAttribArray(L.nor);
      for(const o of D.objects){const P=pose(o.poses,row),body=matOf(P.R,P.p);for(const p of o.parts){const g=p.geometry,local=matOf(rotOfQuat(p.pose.slice(3)),p.pose.slice(0,3));gl.bindBuffer(gl.ARRAY_BUFFER,g.buf);gl.vertexAttribPointer(L.pos,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(L.nor,3,gl.FLOAT,false,24,12);gl.uniformMatrix4fv(L.m,false,mul(body,local));gl.uniform3fv(L.color,p.color);gl.drawArrays(gl.TRIANGLES,0,g.count);}}
      gl.disableVertexAttribArray(L.nor);gl.useProgram(lineProgram);gl.uniformMatrix4fv(N.vp,false,vp);gl.enableVertexAttribArray(N.pos);
      function drawLine(g,color,mode=gl.LINE_STRIP){gl.bindBuffer(gl.ARRAY_BUFFER,g.buf);gl.vertexAttribPointer(N.pos,3,gl.FLOAT,false,0,0);gl.uniform3fv(N.color,color);gl.drawArrays(mode,0,g.count);}
      if($('trails').checked){for(const o of D.objects)if(o.line)drawLine(o.line,[.08,.61,.69]);if(wristLine)drawLine(wristLine,[.90,.40,.07]);}
      for(let i=0;i<markerLines.length;i++){for(let a=0;a<3;a++)drawLine(markerLines[i][a],D.markers[i].pose?[[.9,.2,.2],[.1,.65,.2],[.2,.35,.9]][a]:[.75,.31,.07],gl.LINES);const p=D.markers[i].point,x=vp[0]*p[0]+vp[4]*p[1]+vp[8]*p[2]+vp[12],y=vp[1]*p[0]+vp[5]*p[1]+vp[9]*p[2]+vp[13],ww=vp[3]*p[0]+vp[7]*p[1]+vp[11]*p[2]+vp[15];const el=markerLabels[i];el.style.display=ww>0?'block':'none';el.style.left=((x/ww*.5+.5)*canvas.clientWidth+6)+'px';el.style.top=(canvas.offsetTop+(.5-y/ww*.5)*canvas.clientHeight-8)+'px';}
      for(const m of savedMarkers){for(const axis of m.axes)drawLine(axis,m.color,gl.LINES);const p=m.p,x=vp[0]*p[0]+vp[4]*p[1]+vp[8]*p[2]+vp[12],y=vp[1]*p[0]+vp[5]*p[1]+vp[9]*p[2]+vp[13],ww=vp[3]*p[0]+vp[7]*p[1]+vp[11]*p[2]+vp[15];m.el.style.display=ww>0?'block':'none';m.el.style.opacity=m.r===row?'1':'.65';m.el.style.left=((x/ww*.5+.5)*canvas.clientWidth+6)+'px';m.el.style.top=(canvas.offsetTop+(.5-y/ww*.5)*canvas.clientHeight-8)+'px';}
      if((row+1)*7<=D.wrist.length){const p=pose(D.wrist,row);for(let a=0;a<3;a++){const end=p.p.map((v,i)=>v+p.R[i][a]*.055),g=line(p.p.concat(end));drawLine(g,[[.9,.2,.2],[.1,.65,.2],[.2,.35,.9]][a],gl.LINES);gl.deleteBuffer(g.buf);}}
      canvas.dataset.drawn='yes';canvas.dataset.meshBodies=D.objects.length;canvas.dataset.glError=gl.getError();}
    $('scrub').addEventListener('input',()=>choosePoint(+$('scrub').value));$('play').onclick=()=>{if(D.saved_intent_chain)return;playing=!playing;if(playing&&row===D.source_rows.length-1)setRow(0);playbackTime=D.times_s?.[row]||0;last=null;$('play').textContent=playing?'Pause':'Play';};$('reset').onclick=()=>{cam=JSON.parse(JSON.stringify(home));dirty=true;};$('trails').onchange=()=>dirty=true;
    let pointer=null;canvas.onpointerdown=e=>{pointer={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId);};canvas.onpointerup=()=>pointer=null;canvas.onpointercancel=()=>pointer=null;canvas.onpointermove=e=>{if(!pointer)return;const dx=e.clientX-pointer.x,dy=e.clientY-pointer.y;pointer={x:e.clientX,y:e.clientY};if(e.shiftKey){cam.target[0]+=dx*.001*cam.dist;cam.target[2]+=dy*.001*cam.dist;}else{cam.az-=dx*.006;cam.el=Math.max(-1.4,Math.min(1.4,cam.el+dy*.006));}dirty=true;};canvas.addEventListener('wheel',e=>{e.preventDefault();cam.dist=Math.max(.1,Math.min(5,cam.dist*Math.exp(e.deltaY*.001)));dirty=true;},{passive:false});window.addEventListener('resize',()=>dirty=true);document.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();choosePoint(row+(e.key==='ArrowRight'?1:-1));}});
    setRow(0);function frame(t){if(playing){if(last===null)last=t;if(timedPlayback){playbackTime+=(t-last)/1000;last=t;let next=row;while(next<D.source_rows.length-1&&D.times_s[next+1]<=playbackTime)next++;if(next!==row)setRow(next);}else if(t-last>125){setRow(row+1);last=t;}if(row===D.source_rows.length-1){playing=false;$('play').textContent='Play';}}if(dirty){draw();dirty=false;}requestAnimationFrame(frame);}requestAnimationFrame(frame);
  }catch(error){$('title').textContent='Retained motion unavailable';$('error').hidden=false;$('error').textContent=error.message;console.error(error);}
})();
