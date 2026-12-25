from pathlib import Path
p=Path('/mnt/data/member_profile_update/member.html')
s=p.read_text()
# Profile identity: replace device ID with account credential rows and two copy buttons
old='<div class="profileIdentity"><div id="memberProfileName" class="memberProfileName">মেম্বার</div><small id="memberDeviceLabel" class="memberDeviceLabel"></small><span class="profileMemberStatus"><i></i> সক্রিয়</span></div>'
new='''<div class="profileIdentity"><div id="memberProfileName" class="memberProfileName">মেম্বার</div><div class="profileCredentialLine"><span>ইউজার নেম: <b id="memberProfileUsername">—</b></span><button type="button" class="profileCopyBtn" onclick="copyProfileValue('username')" aria-label="ইউজার নেম কপি করুন" title="ইউজার নেম কপি করুন"><svg viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3"/></svg></button></div><div class="profileCredentialLine"><span>পাসওয়ার্ড: <b>••••••••</b></span><button type="button" class="profileCopyBtn" onclick="copyProfileValue('password')" aria-label="পাসওয়ার্ড সম্পর্কে তথ্য" title="পাসওয়ার্ড"><svg viewBox="0 0 24 24"><rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg></button></div><span class="profileMemberStatus"><i></i> সক্রিয়</span></div>'''
assert old in s
s=s.replace(old,new,1)
# Editor fields
old='''  <label class="profileFieldLabel" for="profileNameInput" data-lang="profileName">নাম</label><input id="profileNameInput" class="profileFieldInput" type="text" placeholder="আপনার নাম">
  <label class="profileFieldLabel" for="profileDeviceInput">Device ID</label><input id="profileDeviceInput" class="profileFieldInput" type="text" placeholder="ABD-B7E4FFA734AC" autocomplete="off">
  <button class="profileSaveButton" type="button" onclick="saveProfileEditor()" data-lang="save">সেভ করুন</button><div id="profileSaveMessage" class="profileSaveMessage" role="status"></div>'''
new='''  <div class="profileEditFieldBox"><label class="profileFieldLabel" for="profileNameInput">প্রোফাইলের নাম</label><input id="profileNameInput" class="profileFieldInput" type="text" placeholder="আপনার নাম" autocomplete="name"></div>
  <div class="profileEditFieldBox"><label class="profileFieldLabel" for="profileUsernameInput">ইউজার নেম</label><input id="profileUsernameInput" class="profileFieldInput" type="text" placeholder="নতুন ইউজার নেম" autocomplete="username" autocapitalize="none" spellcheck="false"></div>
  <div class="profileEditFieldBox"><label class="profileFieldLabel" for="profileCurrentPasswordInput">বর্তমান পাসওয়ার্ড</label><input id="profileCurrentPasswordInput" class="profileFieldInput" type="password" placeholder="পরিবর্তনের আগে বর্তমান পাসওয়ার্ড" autocomplete="current-password"></div>
  <div class="profileEditFieldBox"><label class="profileFieldLabel" for="profileNewPasswordInput">নতুন পাসওয়ার্ড (পরিবর্তন করতে চাইলে)</label><input id="profileNewPasswordInput" class="profileFieldInput" type="password" placeholder="কমপক্ষে ৬ অক্ষর" autocomplete="new-password"></div>
  <button class="profileSaveButton" type="button" onclick="saveProfileEditor()" data-lang="save">সেভ করুন</button><div id="profileSaveMessage" class="profileSaveMessage" role="status"></div>'''
assert old in s
s=s.replace(old,new,1)
# style overrides
insert='''
<style id="profile-credential-refresh">
#other.profileCleanPage{background:radial-gradient(ellipse at 8% 4%,#ffb4ef88,transparent 30%),radial-gradient(ellipse at 95% 22%,#72eaff88,transparent 34%),linear-gradient(145deg,#d99cff 0%,#73bfff 52%,#a78cff 100%)!important}
#other .profileAvatarWrap{width:82px;height:82px;flex:0 0 82px;border-radius:20px!important;background:transparent!important;box-shadow:none!important;overflow:visible!important}
#other .profileAvatarWrap img{width:100%;height:100%;object-fit:contain!important;object-position:center;border-radius:0!important;background:transparent!important}
#other .profileCredentialLine{display:flex;align-items:center;gap:7px;margin-top:4px;color:#fff;font-size:12px;min-width:0}
#other .profileCredentialLine span{min-width:0;overflow-wrap:anywhere}
#other .profileCredentialLine b{font-weight:850;color:#fff}
#other .profileCopyBtn{width:25px;height:25px;flex:0 0 25px;border:0;border-radius:8px;background:#ffffffdf;color:#2733a5;display:grid;place-items:center;box-shadow:0 2px 5px #10105a55;padding:4px}
#other .profileCopyBtn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#other .profileCompactIdentity .memberDeviceLabel{display:none!important}
.profileEditorOverlay{background:radial-gradient(ellipse at 10% 5%,#f4b2ff88,transparent 35%),linear-gradient(145deg,#d8c2ff,#b6e9ff 55%,#e4c5ff)!important}
.profileEditorCard{background:linear-gradient(145deg,#fff,#e5e9ff)!important}
.profileEditFieldBox{margin-top:13px;padding:10px 12px 12px;border-radius:17px;background:linear-gradient(145deg,#fff,#e5edff);border:1px solid #fff;box-shadow:4px 5px 10px #5868a533,inset 0 2px 4px #fff}
.profileEditFieldBox .profileFieldLabel{margin:2px 2px 7px;color:#273b7b}
.profileEditFieldBox .profileFieldInput{margin:0}
.profilePhotoPicker{background:linear-gradient(145deg,#d7c4ff,#a7dfff)!important}
@media(max-width:390px){#other .profileAvatarWrap{width:70px;height:70px;flex-basis:70px}#other .profileCredentialLine{font-size:10px}}
</style>
'''
s=s.replace('<script id="profile-clean-3d-js">',insert+'\n<script id="profile-clean-3d-js">',1)
# replace currentId/renderProfile/openProfileEditor
s=s.replace(''' function currentId(){return localStorage.getItem("abdulla_member_device_id_v2")||window.memberDeviceId||"ABD-B7E4FFA734AC";}
 function renderProfile(){
  const name=localStorage.getItem("abdulla_member_name_v2")||"",photo=localStorage.getItem("abdulla_member_profile_photo_v1")||"",wrap=$("memberAvatarWrap");
  if($("memberProfileName"))$("memberProfileName").textContent=name||"নাম";
  if($("memberDeviceLabel"))$("memberDeviceLabel").textContent="Device ID: "+currentId();
  if(wrap){if(photo){wrap.innerHTML='<img id="memberProfilePhoto" alt="Profile photo">';$("memberProfilePhoto").src=photo;}else{wrap.innerHTML='<div id="memberAvatar" class="memberAvatar"></div>';$ ("memberAvatar").textContent=(name.trim()[0]||"?").toUpperCase();}}
 }
''',''' function currentId(){return localStorage.getItem("abdulla_member_device_id_v2")||window.memberDeviceId||"";}
 function profileUsername(){return window.memberAuthUsername||localStorage.getItem("abdulla_member_username_v1")||"—";}
 function renderProfile(){
  const name=localStorage.getItem("abdulla_member_name_v2")||"",photo=localStorage.getItem("abdulla_member_profile_photo_v1")||"",wrap=$("memberAvatarWrap");
  if($("memberProfileName"))$("memberProfileName").textContent=name||"নাম";
  if($("memberDeviceLabel"))$("memberDeviceLabel").textContent="";
  if($("memberProfileUsername"))$("memberProfileUsername").textContent=profileUsername();
  if(wrap){if(photo){wrap.innerHTML='<img id="memberProfilePhoto" alt="Profile photo">';$("memberProfilePhoto").src=photo;}else{wrap.innerHTML='<div id="memberAvatar" class="memberAvatar"></div>';$("memberAvatar").textContent=(name.trim()[0]||"?").toUpperCase();}}
 }
 window.copyProfileValue=async function(which){if(which==='password'){if(typeof window.showMemberNotice==='function')window.showMemberNotice('পাসওয়ার্ড সুরক্ষিত','নিরাপত্তার কারণে সংরক্ষিত পাসওয়ার্ড দেখা বা কপি করা যায় না। সম্পাদনা থেকে নতুন পাসওয়ার্ড দিন।');else alert('নিরাপত্তার কারণে পাসওয়ার্ড কপি করা যায় না।');return;}const value=profileUsername();try{await navigator.clipboard.writeText(value);if(typeof window.showMemberNotice==='function')window.showMemberNotice('কপি সম্পূর্ণ','ইউজার নেম কপি হয়েছে।');else alert('ইউজার নেম কপি হয়েছে।');}catch(e){const t=document.createElement('textarea');t.value=value;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove();if(typeof window.showMemberNotice==='function')window.showMemberNotice('কপি সম্পূর্ণ','ইউজার নেম কপি হয়েছে।');}};
''',1)
# fix accidental variant if pattern didn't match later check
s=s.replace('''  pendingPhoto=localStorage.getItem("abdulla_member_profile_photo_v1")||"";$ ("profileNameInput").value''','''  pendingPhoto=localStorage.getItem("abdulla_member_profile_photo_v1")||"";$("profileNameInput").value''')
# exact open editor body replacement
start=s.index(' window.openProfileEditor=function(){',s.index('<script id="profile-clean-3d-js">'))
end=s.index(' window.closeProfileEditor=function()',start)
openblock=''' window.openProfileEditor=function(){
  pendingPhoto=localStorage.getItem("abdulla_member_profile_photo_v1")||"";$("profileNameInput").value=localStorage.getItem("abdulla_member_name_v2")||"";$("profileUsernameInput").value=profileUsername()==="—"?"":profileUsername();$("profileCurrentPasswordInput").value="";$("profileNewPasswordInput").value="";
  const img=$("profilePhotoPreview"),initial=$("profilePhotoInitial");$("profileCropOpen").hidden=true;if(pendingPhoto){img.src=pendingPhoto;img.hidden=false;initial.hidden=true;}else{img.hidden=true;initial.hidden=false;initial.textContent=(($("profileNameInput").value||"?").trim()[0]||"?").toUpperCase();}
  $("profileSaveMessage").textContent="";$("profileEditorOverlay").classList.add("show");$("profileEditorOverlay").setAttribute("aria-hidden","false");
 };
'''
s=s[:start]+openblock+s[end:]
# replace photo preview and apply crop flow to retain whole image; leave crop modal functions unused
start=s.index(' window.previewProfilePhoto=function(ev)',s.index('<script id="profile-clean-3d-js">'))
end=s.index(' window.drawProfileCrop=function()',start)
photo=''' window.previewProfilePhoto=function(ev){const file=ev.target.files&&ev.target.files[0];ev.target.value="";if(!file||!file.type.startsWith("image/"))return;if(file.size>8*1024*1024){$("profileSaveMessage").textContent="ছবির আকার ৮ MB-এর মধ্যে রাখুন";return;}const reader=new FileReader();reader.onload=()=>{const im=new Image();im.onload=()=>{const max=1200,scale=Math.min(1,max/Math.max(im.naturalWidth,im.naturalHeight)),c=document.createElement("canvas");c.width=Math.max(1,Math.round(im.naturalWidth*scale));c.height=Math.max(1,Math.round(im.naturalHeight*scale));c.getContext("2d").drawImage(im,0,0,c.width,c.height);pendingPhoto=c.toDataURL("image/jpeg",.88);$("profilePhotoPreview").src=pendingPhoto;$("profilePhotoPreview").hidden=false;$("profilePhotoInitial").hidden=true;$("profileCropOpen").hidden=true;};im.onerror=()=>$("profileSaveMessage").textContent="ছবিটি খোলা যায়নি";im.src=String(reader.result||"");};reader.readAsDataURL(file);};
'''
s=s[:start]+photo+s[end:]
# replace saveProfileEditor
start=s.index(' window.saveProfileEditor=function(){',s.index('<script id="profile-clean-3d-js">'))
end=s.index(' window.toggleProfileLanguage=',start)
save=''' window.saveProfileEditor=async function(){
  const name=($("profileNameInput").value||"").trim(),username=($("profileUsernameInput").value||"").trim().toLowerCase(),currentPassword=$("profileCurrentPasswordInput").value,newPassword=$("profileNewPasswordInput").value;
  if(!name){$("profileSaveMessage").textContent="নাম লিখুন";return;}
  const oldUsername=profileUsername(),credentialsChanged=(username&&username!==oldUsername)||!!newPassword;
  if(credentialsChanged&&!currentPassword){$("profileSaveMessage").textContent="ইউজার নেম বা পাসওয়ার্ড বদলাতে বর্তমান পাসওয়ার্ড লিখুন";return;}
  if(username&&!/^[a-z0-9_.-]{3,40}$/.test(username)){$("profileSaveMessage").textContent="ইউজার নেমে ৩–৪০টি ইংরেজি অক্ষর, সংখ্যা বা . _ - ব্যবহার করুন";return;}
  if(newPassword&&newPassword.length<6){$("profileSaveMessage").textContent="নতুন পাসওয়ার্ড অন্তত ৬ অক্ষরের হতে হবে";return;}
  const btn=document.querySelector("#profileEditorOverlay .profileSaveButton");if(btn)btn.disabled=true;$("profileSaveMessage").textContent="সেভ হচ্ছে…";
  try{
   if(credentialsChanged){if(typeof window.updateMemberLoginCredentials!=="function")throw Error("লগইন সেবা প্রস্তুত নয়। পেজ রিফ্রেশ করে আবার চেষ্টা করুন।");await window.updateMemberLoginCredentials({username,currentPassword,newPassword});}
   localStorage.setItem("abdulla_member_name_v2",name);if(pendingPhoto)localStorage.setItem("abdulla_member_profile_photo_v1",pendingPhoto);else localStorage.removeItem("abdulla_member_profile_photo_v1");window.memberDisplayName=name;renderProfile();window.closeProfileEditor();
   if(credentialsChanged){if(typeof window.showMemberNotice==="function")window.showMemberNotice("পরিবর্তন সেভ হয়েছে","নতুন ইউজার নেম/পাসওয়ার্ড দিয়ে আবার লগইন করুন।");setTimeout(()=>window.secureMemberLogout?window.secureMemberLogout():location.replace("./index.html"),900);}
   else if(typeof window.showMemberNotice==="function")window.showMemberNotice("সফলভাবে সেভ হয়েছে","প্রোফাইলের নাম ও সম্পূর্ণ ছবি সংরক্ষণ করা হয়েছে।");
  }catch(e){$("profileSaveMessage").textContent=e?.message||"সেভ করা যায়নি। আবার চেষ্টা করুন।";}finally{if(btn)btn.disabled=false;}
 };
'''
s=s[:start]+save+s[end:]
p.write_text(s)
print('patched',len(s))
