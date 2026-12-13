const form = document.getElementById("analyze-form");
const description = document.getElementById("description");
const evidence = document.getElementById("evidence");
const fileChip = document.getElementById("file-chip");
const analyzeBtn = form.querySelector("button");
let reportCount = 0, criticalCount = 0, latestReport = null;

document.getElementById("today").textContent = new Date().toLocaleDateString("en-IN",{day:"2-digit",month:"short",year:"numeric"});
description.addEventListener("input",()=>document.getElementById("char-count").textContent=`${description.value.length} / 3000`);
evidence.addEventListener("change",()=>{
  const f=evidence.files[0];
  fileChip.hidden=!f;
  if(f) fileChip.textContent=`📎 ${f.name} · ${(f.size/1024/1024).toFixed(2)} MB`;
});

form.addEventListener("submit",async(e)=>{
  e.preventDefault();
  const text=description.value.trim(), file=evidence.files[0];
  if(!text && !file){alert("Please describe the emergency or attach a file.");return;}
  if(file && file.size>10*1024*1024){alert("Please choose a file smaller than 10 MB.");return;}
  setLoading(true);
  const body=new FormData();
  body.append("description",text);
  body.append("location",document.getElementById("location").value.trim());
  body.append("language",document.getElementById("language").value);
  if(file) body.append("file",file);
  try{
    const response=await fetch("/api/analyze",{method:"POST",body});
    const data=await response.json();
    if(!response.ok) throw new Error(data.detail||"Analysis failed");
    latestReport=data;
    renderResult(data);
    reportCount++; if(data.urgency==="CRITICAL"||data.urgency==="HIGH")criticalCount++;
    document.getElementById("stat-total").textContent=reportCount;
    document.getElementById("stat-critical").textContent=criticalCount;
    addHistory(data);
  }catch(err){
    alert(`Could not analyze report: ${err.message}\n\nCheck that the backend is running and your Gemini API key is configured.`);
  }finally{setLoading(false);}
});

function setLoading(on){
  document.getElementById("empty-state").hidden=true;
  document.getElementById("analysis-result").hidden=true;
  document.getElementById("loading-state").hidden=!on;
  analyzeBtn.disabled=on;
  analyzeBtn.innerHTML=on?"<span>◌</span> Analyzing...":"<span>✳</span> Analyze emergency <b>→</b>";
}
function escapeHTML(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function renderResult(d){
  const box=document.getElementById("analysis-result"); box.hidden=false;
  const urgency=(d.urgency||"MEDIUM").toUpperCase();
  const actions=(d.immediate_actions||[]).map(x=>`<li>${escapeHTML(x)}</li>`).join("");
  const missing=(d.missing_information||[]).map(x=>`<li>${escapeHTML(x)}</li>`).join("");
  const resources=(d.resource_types||[]).map(x=>`<li>${escapeHTML(x)}</li>`).join("");
  box.innerHTML=`<div class="result-content">
    <div class="severity ${urgency.toLowerCase()}"><span>URGENCY ASSESSMENT</span><strong>${escapeHTML(urgency)}</strong></div>
    <div class="summary">${escapeHTML(d.summary||"No summary available.")}</div>
    <div class="meta-grid">
      <div class="meta-box"><small>Incident type</small><b>${escapeHTML(d.category||"Other")}</b></div>
      <div class="meta-box"><small>Location</small><b>${escapeHTML(d.location||"Not provided")}</b></div>
      <div class="meta-box"><small>People affected</small><b>${escapeHTML(d.people_affected||"Not specified")}</b></div>
      <div class="meta-box"><small>Confidence</small><b>${escapeHTML(d.confidence||"Not stated")}</b></div>
    </div>
    <h4>Recommended immediate actions</h4><ol>${actions||"<li>Contact the appropriate emergency service if anyone is in danger.</li>"}</ol>
    ${missing?`<h4>Information still needed</h4><ul>${missing}</ul>`:""}
    ${resources?`<h4>Relevant resource types</h4><ul>${resources}</ul>`:""}
    <div class="result-actions"><button id="download-report">↓ Download report</button><button id="copy-report">▣ Copy summary</button></div>
    <p style="font-size:9px;color:#a0a9b7;margin-top:12px">${escapeHTML(d.safety_note||"AI-generated guidance can be wrong. Verify information with emergency professionals.")}</p>
  </div>`;
  document.getElementById("download-report").onclick=()=>downloadReport(d);
  document.getElementById("copy-report").onclick=()=>navigator.clipboard.writeText(formatReport(d)).then(()=>alert("Report copied."));
}
function formatReport(d){return `RESQAI EMERGENCY REPORT\nGenerated: ${new Date().toLocaleString()}\nCategory: ${d.category}\nUrgency: ${d.urgency}\nLocation: ${d.location||"Not provided"}\nSummary: ${d.summary}\n\nIMMEDIATE ACTIONS\n${(d.immediate_actions||[]).map((x,i)=>`${i+1}. ${x}`).join("\n")}\n\nInformation needed: ${(d.missing_information||[]).join("; ")}\n\nDISCLAIMER: AI-generated guidance. Contact official emergency services for real emergencies.`;}
function downloadReport(d){
  const blob=new Blob([formatReport(d)],{type:"text/plain"});
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=`resqai-report-${Date.now()}.txt`;a.click();URL.revokeObjectURL(a.href);
}
function addHistory(d){
  const list=document.getElementById("history-list");
  if(list.querySelector(".history-empty"))list.innerHTML="";
  const item=document.createElement("div");item.className="history-item";
  item.innerHTML=`<span class="history-dot"></span><div><b>${escapeHTML(d.category||"Emergency report")}</b><small>${new Date().toLocaleTimeString([], {hour:"2-digit",minute:"2-digit"})} · ${escapeHTML(d.location||"Location not provided")}</small></div><strong>${escapeHTML(d.urgency||"")}</strong>`;
  list.prepend(item);
}
document.getElementById("clear-history").addEventListener("click",()=>{document.getElementById("history-list").innerHTML='<div class="history-empty">Your analyzed reports will appear here.</div>';});
