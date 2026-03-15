/* EduPredict — Main JS */

const predictForm = document.getElementById("predictForm");
if (predictForm) {
  predictForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn = document.getElementById("submitBtn");
    const resultBox = document.getElementById("resultBox");
    const payload = {
      name:          document.getElementById("student_name").value.trim(),
      student_id:    document.getElementById("student_id").value.trim(),
      email:         document.getElementById("alert_email").value.trim(),
      attendance:    parseFloat(document.getElementById("attendance").value),
      midterm_score: parseFloat(document.getElementById("midterm_score").value),
    };
    if (!payload.name || !payload.student_id) { alert("Please fill in Student Name and ID."); return; }
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Analyzing...';
    resultBox.style.display = "none";
    try {
      const res  = await fetch("/predict", { method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload) });
      const data = await res.json();
      if (data.error) { alert("Error: " + data.error); return; }
      const isPass = data.prediction === "Pass";
      const emailNote = data.email_sent
        ? `<div style="margin-top:8px;background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.18);border-radius:5px;padding:6px 10px;font-size:0.76rem;color:#f87171;"><i class="bi bi-envelope-fill me-1"></i>Alert email sent to <strong>${data.student_id}</strong>'s faculty.</div>`
        : "";
      resultBox.innerHTML = `
        <div class="${isPass ? "result-pass" : "result-fail"}">
          <div class="text-center mb-3">
            <div style="font-size:2rem;margin-bottom:3px;">${isPass ? "🎓" : "⚠️"}</div>
            <div class="${isPass ? "res-pass-label" : "res-fail-label"}">${isPass ? "PASS" : "FAIL"}</div>
            <div style="font-size:0.78rem;color:var(--text2);margin-top:4px;">Based on attendance & midterm score</div>
          </div>
          <div class="row g-2 mb-3">
            <div class="col-6"><div style="font-size:0.7rem;color:var(--text3);">Student</div><div style="font-weight:600;font-size:0.88rem;">${data.student_name}</div><div style="font-size:0.7rem;color:var(--text3);">ID: ${data.student_id}</div></div>
            <div class="col-3"><div style="font-size:0.7rem;color:var(--text3);">Attendance</div><div style="font-weight:600;font-size:1rem;">${data.attendance}%</div></div>
            <div class="col-3"><div style="font-size:0.7rem;color:var(--text3);">Midterm</div><div style="font-weight:600;font-size:1rem;">${data.midterm_score}/100</div></div>
          </div>
          <div style="border-top:1px solid rgba(255,255,255,0.07);padding-top:10px;">
            <div class="row g-2">
              <div class="col-6"><div style="font-size:0.7rem;color:var(--text3);margin-bottom:3px;">Pass Probability</div><div class="prob-bar"><div class="prob-fill" style="width:${data.pass_probability}%;background:var(--success);"></div></div><div style="font-size:0.76rem;font-weight:600;color:var(--success);margin-top:2px;">${data.pass_probability}%</div></div>
              <div class="col-6"><div style="font-size:0.7rem;color:var(--text3);margin-bottom:3px;">Fail Probability</div><div class="prob-bar"><div class="prob-fill" style="width:${data.fail_probability}%;background:var(--danger);"></div></div><div style="font-size:0.76rem;font-weight:600;color:var(--danger);margin-top:2px;">${data.fail_probability}%</div></div>
            </div>
          </div>
          ${emailNote}
        </div>`;
      resultBox.style.display = "block";
      resultBox.scrollIntoView({ behavior:"smooth", block:"nearest" });
    } catch { alert("Network error. Please try again."); }
    finally {
      btn.disabled = false;
      btn.innerHTML = '<i class="bi bi-cpu me-2"></i>Predict Performance';
    }
  });
}

const contactForm = document.getElementById("contactForm");
if (contactForm) {
  contactForm.addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn = contactForm.querySelector('button[type="submit"]');
    btn.disabled = true; btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Sending...';
    try {
      await fetch("/contact/submit", { method:"POST", headers:{"Content-Type":"application/json"},
        body: JSON.stringify({ name:document.getElementById("cName").value, email:document.getElementById("cEmail").value, message:document.getElementById("cMessage").value }) });
      contactForm.reset();
      document.getElementById("contactSuccess").style.display = "block";
    } finally { btn.disabled = false; btn.innerHTML = '<i class="bi bi-send me-2"></i>Send Message'; }
  });
}
