from pathlib import Path
p=Path('/mnt/data/hostl_ach_fix/index.js')
s=p.read_text()
needle='''app.get("/api/account", requireAccount, async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const a=accountDb.byId[req.hostlUserId];
  const dailyModeMigrated=ensureRewardedDailyCubitMode(a);
  if(dailyModeMigrated||repairSpecialPromoEntitlements(a)){a.updatedAt=new Date().toISOString();await saveAccounts();}
  // Returning the already-verified token lets the browser restore its local copy from
  // the HttpOnly cookie after a reload without asking Google to sign in again.
  res.json({ ok: true, token: req.hostlSessionToken, account: publicAccount(a) });
});
'''
insert=needle+'''
// Signed-in achievements earned during a solo/offline run still need to be banked
// on the account. Only IDs with a server-defined reward are accepted; the server
// creates the permanent record and applies its reward exactly once.
app.post("/api/achievements/unlock", requireAccount, async (req, res) => {
  try {
    const id=safeText(req.body?.id,64);
    const context={species:safeText(req.body?.context?.species,24).toLowerCase()};
    if(!id || !verifiedAchievementReward(id,context)) {
      return res.status(400).json({ok:false,error:"invalid_achievement"});
    }
    const result=await recordVerifiedAchievement(req.hostlUserId,id,context);
    const a=accountDb.byId[req.hostlUserId];
    if(!a) return res.status(404).json({ok:false,error:"account_missing"});
    return res.json({ok:true,...result,account:publicAccount(a)});
  } catch(err) {
    console.error("HOSTL achievement save failed:",err?.message||err);
    return res.status(503).json({ok:false,error:"achievement_save_failed"});
  }
});
'''
if needle not in s: raise SystemExit('server insertion point not found')
s=s.replace(needle,insert,1)
p.write_text(s)

p=Path('/mnt/data/hostl_ach_fix/public/index.html')
s=p.read_text()
s=s.replace('''      if (!m.achievements || typeof m.achievements !== "object") m.achievements = {};
      if (typeof m.starterPetType !== "string") m.starterPetType = "";''','''      if (!m.achievements || typeof m.achievements !== "object") m.achievements = {};
      if (!m.guestAchievements || typeof m.guestAchievements !== "object" || Array.isArray(m.guestAchievements)) m.guestAchievements = {};
      if (typeof m.starterPetType !== "string") m.starterPetType = "";''',1)
s=s.replace('''    achievements: {},
    starterPetType: "", starterPetName: "", starterPetGender: "Male",''','''    achievements: {}, guestAchievements: {},
    starterPetType: "", starterPetName: "", starterPetGender: "Male",''',1)
s=s.replace('''    delete saveCopy.achievements;
    saveCopy.speciesCards=''','''    delete saveCopy.achievements;
    // Guest achievement records are persisted separately from account achievements.
    saveCopy.guestAchievements = (typeof guestAchievementSession === "object" && guestAchievementSession) ? {...guestAchievementSession} : {};
    saveCopy.speciesCards=''',1)
s=s.replace('''let guestAchievementSession={};''','''let guestAchievementSession=(meta.guestAchievements && typeof meta.guestAchievements==="object" && !Array.isArray(meta.guestAchievements)) ? {...meta.guestAchievements} : {};
let achievementPendingKeys=new Set();''',1)
old='''  if(account){
    if(account.achievements[id])return false;
    // Signed-in permanent rewards are server-verified. In an online world the
    // authoritative room will send the achievement/account snapshot. Offline
    // runs can preview the achievement for this session, but cannot mint account value.
    if(net?.room)return false;
    account.achievements[id]={at:Date.now(),species:context.species||"",rewardSummary:"Offline session — permanent reward not banked",offlineUnverified:true};
    updateAchievementUI();
    queueAchievementToast(def,"Offline session · connect to an online HOSTL world to bank permanent achievement rewards");
    return true;
  }
'''
new='''  if(account){
    if(account.achievements[id] || achievementPendingKeys.has(id))return false;
    // Online rooms record achievements through authoritative WorldRoom hooks.
    // Solo/offline account play uses a dedicated server endpoint so the unlock
    // and its one-time reward are saved to Firestore immediately.
    if(net?.room)return false;
    achievementPendingKeys.add(id);
    Promise.resolve(window.__hostlRecordAchievement?.(id,context)).then(result=>{
      if(result?.account){
        const saved=result.account;
        if(typeof window.__hostlAcceptAccountSnapshot==="function") window.__hostlAcceptAccountSnapshot(saved);
      }
      const latest=achievementAccountBridge();
      if(result?.ok && latest?.achievements?.[id] && result?.granted){
        queueAchievementToast(def,result.achievements?.[0]?.rewardSummary||def.rewardText);
      }
      updateAchievementUI();
    }).catch(()=>{}).finally(()=>achievementPendingKeys.delete(id));
    return true;
  }
'''
if old not in s: raise SystemExit('unlock branch not found')
s=s.replace(old,new,1)
s=s.replace('''      guestAchievementSession={};
      for(const [id,entry] of pending) unlockAchievement(id,{species:entry?.species||""});
    } else {
      // Logging out starts a fresh temporary guest achievement session.
      guestAchievementSession={};
    }
    updateAchievementUI();''','''      guestAchievementSession={};
      try{saveMeta();}catch(_){}
      for(const [id,entry] of pending) unlockAchievement(id,{species:entry?.species||""});
    } else {
      // Logging out starts a fresh guest profile after guest achievements were
      // already migrated to the signed-in account, if any.
      guestAchievementSession={};
      try{saveMeta();}catch(_){}
    }
    updateAchievementUI();''',1)
# Add bridge endpoint next to syncAchievementAccountBridge definition.
needle='''function syncAchievementAccountBridge(){
'''
bridge='''window.__hostlRecordAchievement = async function(id,context={}){
  if(!accountState.loggedIn || !hostlSessionToken) return {ok:false};
  try{
    const response=await fetch("/api/achievements/unlock",{
      method:"POST",headers:{"Content-Type":"application/json",...accountAuthHeaders()},
      credentials:"same-origin",cache:"no-store",
      body:JSON.stringify({id:String(id||""),context:{species:String(context?.species||"")}})
    });
    const data=await response.json().catch(()=>({}));
    if(!response.ok || !data?.account) return {ok:false,error:data?.error||"achievement_save_failed"};
    setAccountFromServer(data.account);
    saveAccountSession();
    syncAchievementAccountBridge();
    syncAccountUi();
    return data;
  }catch(_){return {ok:false,error:"network_error"};}
};

'''+needle
if needle not in s: raise SystemExit('bridge insertion point not found')
s=s.replace(needle,bridge,1)
p.write_text(s)
