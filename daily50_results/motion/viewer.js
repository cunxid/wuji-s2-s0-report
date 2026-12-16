/* Recorded transforms only. Math and WebGL rendering follow s2/s2loop/trajectory_viewer.js. */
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
    async function unpack(url){const response=await fetch(url);if(!response.ok)throw Error('Motion asset unavailable ('+response.status+'): '+url);return new Response(response.body.pipeThrough(new DecompressionStream('gzip')));}
    const file=new URLSearchParams(location.search).get('data');
    if(!file || !/^t\d{2}_[a-z]+[0-9]*\.json\.gz$/.test(file))throw Error('Choose a retained task record from the task page.');
    const response=await unpack(file);const D=await response.json();
    $('title').textContent=D.task.toUpperCase()+' · '+D.kind+(D.kind==='planned'?' planned reference':' executed motion');
    if(D.kind==='planned')$('note').textContent='Orange: saved wrist axes and path · Blue: saved object path · Drag: orbit · Shift-drag: pan · Scroll: zoom. Playback advances only saved reference rows; this is not a native execution video.';
    if(D.static_only)$('note').textContent='Two saved static object targets only. No connecting path, timing, wrist binding or execution was generated. Use the slider to inspect each target.';
    if(D.wrist_only)$('note').textContent='Orange: saved wrist/palm plan and orientation axes. Object reference and finger poses were not retained in this archive. No object motion is invented.';
    if(D.static_preview){$('note').textContent='Static preview: all labeled target markers are independent saved requests. The object remains at its saved initial pose. No grasp alternatives, wrist solution or hand path is animated.';$('play').disabled=true;$('scrub').disabled=true;}
    if(D.object_only_request){$('title').textContent=D.task.toUpperCase()+' · 保存的抓取输入 · 物体位置（无腕部目标）';$('note').textContent='仅保存物体 ID 与抓取参数，未保存数值腕部目标或目标轨迹。画面显示保存的物体初始位置，不代表计划动作或执行。';}
    $('source').textContent=D.attempt_id+' · '+D.source_frame_count.toLocaleString()+(D.kind==='planned'?' saved reference rows · ':' recorded frames · ')+D.source_rows.length+' displayed frames';
    D.limitations.concat(['Record SHA-256: '+D.source.sha256,'Pose source: '+D.source.path,'Source channels: '+D.channels_read.join(', '),'Materials are solid source colors; textures and background furnishings are omitted.']).forEach(t=>{const li=document.createElement('li');li.textContent=t;$('limits').appendChild(li);});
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
    const markerLabels=(D.markers||[]).map((marker,i)=>{const el=document.createElement('span');el.textContent=String(i+1);el.title=marker.label+' · '+marker.source_pointer;el.style.cssText='position:absolute;pointer-events:none;background:#923b12;color:white;padding:2px 4px;border-radius:3px;font:11px system-ui';document.body.appendChild(el);const li=document.createElement('li');li.textContent=(i+1)+'. '+marker.label+' — '+marker.source_path+marker.source_pointer;$('limits').appendChild(li);return el;});
    const markerLines=(D.markers||[]).map(marker=>{const P=marker.pose?{p:marker.pose.slice(0,3),R:rotOfQuat(marker.pose.slice(3))}:{p:marker.point,R:I3};return [0,1,2].map(a=>{const length=marker.pose?.035:.012,start=P.p.map((v,i)=>v-(marker.pose?0:P.R[i][a]*length)),end=P.p.map((v,i)=>v+P.R[i][a]*length);return line(start.concat(end));});});
    const wristLine=D.wrist.length?line(positions(D.wrist)):null;
    function pose(a,i){const o=i*7;return {p:a.slice(o,o+3),R:rotOfQuat(a.slice(o+3,o+7))};}
    const centers=D.objects.filter(o=>o.trail||D.static_preview).map(o=>o.poses.slice(0,3)).filter(p=>p[2]>.6&&p[2]<1.7);
    if(D.static_preview)for(const marker of D.markers||[])centers.push(marker.point);
    if(D.wrist.length)centers.push(D.wrist.slice(0,3));
    const target=centers.length?[0,1,2].map(i=>centers.reduce((s,p)=>s+p[i],0)/centers.length):[-.4,-.3,1];
    const home={target,az:1.05,el:.45,dist:D.static_preview?Math.max(.7,...centers.map(p=>Math.hypot(...p.map((v,i)=>v-target[i]))*3)):1.05};let cam=JSON.parse(JSON.stringify(home)),row=0,dirty=true,playing=false,last=0;
    $('scrub').max=D.source_rows.length-1;
    function setRow(r){row=Math.max(0,Math.min(D.source_rows.length-1,r));$('scrub').value=row;$('readout').textContent=D.static_preview?'Static · '+(D.markers||[]).length+' saved target markers':(D.kind==='planned'?'Saved row ':'Tick ')+D.source_rows[row]+(D.times_s?' · '+D.times_s[row].toFixed(2)+' s':'')+' · '+(D.kind==='planned'?D.phase:(D.policy_drove[row]?'S0 policy active':'ordinary / idle'));canvas.dataset.sourceRow=D.source_rows[row];dirty=true;}
    function draw(){const ratio=Math.min(devicePixelRatio||1,2),w=Math.round(canvas.clientWidth*ratio),h=Math.round(canvas.clientHeight*ratio);if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}const eye=[cam.target[0]+cam.dist*Math.cos(cam.el)*Math.cos(cam.az),cam.target[1]+cam.dist*Math.cos(cam.el)*Math.sin(cam.az),cam.target[2]+cam.dist*Math.sin(cam.el)];const vp=mul(perspective(.70,w/h,.01,20),lookAt(eye,cam.target,[0,0,1]));gl.viewport(0,0,w,h);gl.clearColor(.93,.95,.97,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.useProgram(program0);gl.uniformMatrix4fv(L.vp,false,vp);gl.enableVertexAttribArray(L.pos);gl.enableVertexAttribArray(L.nor);
      for(const o of D.objects){const P=pose(o.poses,row),body=matOf(P.R,P.p);for(const p of o.parts){const g=p.geometry,local=matOf(rotOfQuat(p.pose.slice(3)),p.pose.slice(0,3));gl.bindBuffer(gl.ARRAY_BUFFER,g.buf);gl.vertexAttribPointer(L.pos,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(L.nor,3,gl.FLOAT,false,24,12);gl.uniformMatrix4fv(L.m,false,mul(body,local));gl.uniform3fv(L.color,p.color);gl.drawArrays(gl.TRIANGLES,0,g.count);}}
      gl.disableVertexAttribArray(L.nor);gl.useProgram(lineProgram);gl.uniformMatrix4fv(N.vp,false,vp);gl.enableVertexAttribArray(N.pos);
      function drawLine(g,color,mode=gl.LINE_STRIP){gl.bindBuffer(gl.ARRAY_BUFFER,g.buf);gl.vertexAttribPointer(N.pos,3,gl.FLOAT,false,0,0);gl.uniform3fv(N.color,color);gl.drawArrays(mode,0,g.count);}
      if($('trails').checked){for(const o of D.objects)if(o.line)drawLine(o.line,[.08,.61,.69]);if(wristLine)drawLine(wristLine,[.90,.40,.07]);}
      for(let i=0;i<markerLines.length;i++){for(let a=0;a<3;a++)drawLine(markerLines[i][a],D.markers[i].pose?[[.9,.2,.2],[.1,.65,.2],[.2,.35,.9]][a]:[.75,.31,.07],gl.LINES);const p=D.markers[i].point,x=vp[0]*p[0]+vp[4]*p[1]+vp[8]*p[2]+vp[12],y=vp[1]*p[0]+vp[5]*p[1]+vp[9]*p[2]+vp[13],ww=vp[3]*p[0]+vp[7]*p[1]+vp[11]*p[2]+vp[15];const el=markerLabels[i];el.style.display=ww>0?'block':'none';el.style.left=((x/ww*.5+.5)*canvas.clientWidth+6)+'px';el.style.top=(canvas.offsetTop+(.5-y/ww*.5)*canvas.clientHeight-8)+'px';}
      if(D.wrist.length){const p=pose(D.wrist,row);for(let a=0;a<3;a++){const end=p.p.map((v,i)=>v+p.R[i][a]*.055),g=line(p.p.concat(end));drawLine(g,[[.9,.2,.2],[.1,.65,.2],[.2,.35,.9]][a],gl.LINES);gl.deleteBuffer(g.buf);}}
      canvas.dataset.drawn='yes';canvas.dataset.meshBodies=D.objects.length;canvas.dataset.glError=gl.getError();}
    $('scrub').addEventListener('input',()=>{playing=false;$('play').textContent='Play';setRow(+$('scrub').value);});$('play').onclick=()=>{playing=!playing;if(playing&&row===D.source_rows.length-1)setRow(0);$('play').textContent=playing?'Pause':'Play';};$('reset').onclick=()=>{cam=JSON.parse(JSON.stringify(home));dirty=true;};$('trails').onchange=()=>dirty=true;
    let pointer=null;canvas.onpointerdown=e=>{pointer={x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId);};canvas.onpointerup=()=>pointer=null;canvas.onpointercancel=()=>pointer=null;canvas.onpointermove=e=>{if(!pointer)return;const dx=e.clientX-pointer.x,dy=e.clientY-pointer.y;pointer={x:e.clientX,y:e.clientY};if(e.shiftKey){cam.target[0]+=dx*.001*cam.dist;cam.target[2]+=dy*.001*cam.dist;}else{cam.az-=dx*.006;cam.el=Math.max(-1.4,Math.min(1.4,cam.el+dy*.006));}dirty=true;};canvas.addEventListener('wheel',e=>{e.preventDefault();cam.dist=Math.max(.1,Math.min(5,cam.dist*Math.exp(e.deltaY*.001)));dirty=true;},{passive:false});window.addEventListener('resize',()=>dirty=true);document.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();setRow(row+(e.key==='ArrowRight'?1:-1));}});
    setRow(0);function frame(t){if(playing&&t-last>125){setRow(row+1);last=t;if(row===D.source_rows.length-1){playing=false;$('play').textContent='Play';}}if(dirty){draw();dirty=false;}requestAnimationFrame(frame);}requestAnimationFrame(frame);
  }catch(error){$('title').textContent='Retained motion unavailable';$('error').hidden=false;$('error').textContent=error.message;console.error(error);}
})();
