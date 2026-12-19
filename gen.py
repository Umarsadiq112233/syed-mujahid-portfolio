def icon(d): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I={
"desk":'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
"phone":'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
"cal":'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
"plane":'<path d="M22 3 2 11l7 3 3 7z"/><path d="m9 14 13-11"/>',
"folder":'<path d="M3 7a2 2 0 0 1 2-2h4l2 3h8a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
"lock":'<rect x="5" y="11" width="14" height="10" rx="3"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
"cap":'<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 3 9 3 12 0v-5"/>',
"globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18-3-3-3-15 0-18z"/>',
"mail":'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
"chat":'<path d="M21 12a9 9 0 0 1-13 8l-5 1 1.5-4.5A9 9 0 1 1 21 12z"/>',
"home":'<path d="m3 11 9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
"work":'<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
"grid":'<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>'}
services="".join(f'<article class="glass rv" style="--c1:{a};--c2:{b};--d:{n%3*.1}s"><span class="ic">{icon(I[k])}</span><h3>{t}</h3><p>{d}</p></article>' for n,(k,a,b,t,d) in enumerate([
("desk","#0a84ff","#5ac8fa","Front Desk &amp; Reception","Greeting clients, visitors and vendors with a warm, professional manner."),
("phone","#30d158","#63e6be","Phone &amp; Correspondence","Handling calls, messages, emails, letters and packages."),
("cal","#ff453a","#ff9f0a","Calendar &amp; Meetings","Scheduling appointments, booking rooms and preparing materials and AV equipment."),
("plane","#5e5ce6","#bf5af2","Travel Arrangements","Booking flights and hotels and organizing transport itineraries."),
("folder","#ff9f0a","#ffd60a","Filing &amp; Records","Organizing and maintaining digital and physical files for easy retrieval."),
("lock","#ff375f","#bf5af2","Discretion","Handling company data and client information with strict confidentiality.")]))
jobs="".join(f'<article class="glass job rv"><div class="row"><span class="logo" style="--c1:{a};--c2:{b}">{l}</span><div><h3>Office Assistant</h3><p>{co}</p></div><span class="chip">{when}</span></div><ul>'+"".join(f"<li>{x}</li>" for x in items)+"</ul></article>" for l,a,b,co,when,items in [
("G","#0a84ff","#5e5ce6","Gillette Pakistan Ltd · Islamabad","Aug 2022 – May 2025",["Sorted, routed and answered emails, letters and packages","Supported the front desk for clients, visitors and vendors","Answered incoming calls, took messages and directed inquiries"]),
("H","#ff375f","#ff9f0a","Hashoo Group · Islamabad","May 2020 – Nov 2021",["Scheduled appointments and kept corporate calendars up to date","Reserved conference rooms and prepared meeting materials","Booked flights, hotels and transport for team members"])])
tabs="".join(f'<a href="#{h}">{icon(I[k])}<span>{t}</span></a>' for h,k,t in [("home","home","Home"),("skills","grid","Skills"),("experience","work","Work"),("contact","chat","Contact")])
CSS='''
:root{--ink:#1d1d1f;--mute:#5f6070;--blue:#0a84ff;--ease:cubic-bezier(.2,.8,.2,1)}
*{margin:0;padding:0;box-sizing:border-box}html{scroll-behavior:smooth}
body{font:16px/1.6 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,sans-serif;color:var(--ink);background:#eef1fb;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.bg{position:fixed;inset:0;z-index:-1;overflow:hidden}
.bg i{position:absolute;width:62vmax;height:62vmax;border-radius:50%;opacity:.75;animation:drift 18s ease-in-out infinite alternate}
.bg i:nth-child(1){background:radial-gradient(closest-side,#6ea8ff,transparent);top:-22vmax;left:-18vmax}
.bg i:nth-child(2){background:radial-gradient(closest-side,#d28bff,transparent);top:-8vmax;right:-24vmax;animation-delay:-6s}
.bg i:nth-child(3){background:radial-gradient(closest-side,#ff9fb6,transparent);bottom:-24vmax;left:8vmax;animation-delay:-11s}
.bg i:nth-child(4){background:radial-gradient(closest-side,#6fe3d6,transparent);bottom:-12vmax;right:-14vmax;animation-delay:-3s}
@keyframes drift{to{transform:translate(12vmax,9vmax) scale(1.18)}}
.glass{background:linear-gradient(140deg,rgba(255,255,255,.72),rgba(255,255,255,.38));-webkit-backdrop-filter:blur(28px) saturate(180%);backdrop-filter:blur(28px) saturate(180%);border:1px solid rgba(255,255,255,.75);box-shadow:inset 0 1px 0 #fff,0 18px 50px rgba(50,60,120,.13);border-radius:30px}
.w{max-width:1040px;margin:auto;padding:0 20px}
nav{position:fixed;z-index:5;top:14px;left:50%;transform:translateX(-50%);display:flex;gap:4px;padding:6px;border-radius:40px}
nav a{display:flex;align-items:center;gap:7px;padding:8px 18px;border-radius:30px;font-size:14px;font-weight:600;color:var(--mute);transition:.35s var(--ease)}
nav a.on{background:#fff;color:var(--blue);box-shadow:0 4px 14px rgba(40,50,110,.16)}
svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}
header{padding:104px 0 30px}
.hero{display:grid;grid-template-columns:1fr 340px;gap:48px;align-items:center;padding:54px;border-radius:44px;animation:up .9s var(--ease) both}
.status{display:inline-flex;align-items:center;gap:9px;padding:6px 15px;border-radius:30px;background:#fff9;font-size:13px;font-weight:600}
.status i{width:9px;height:9px;border-radius:50%;background:#30d158;animation:pulse 1.8s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 #30d15899}100%{box-shadow:0 0 0 10px #30d15800}}
h1{font-size:clamp(38px,6vw,66px);line-height:1.04;letter-spacing:-.035em;font-weight:800;margin:18px 0 8px}
h1 span{display:block;background:linear-gradient(90deg,#0a84ff,#5e5ce6,#bf5af2,#ff375f,#0a84ff);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 7s linear infinite}
@keyframes shine{to{background-position:-300% 0}}
.role{font-size:20px;font-weight:600;color:var(--mute)}.hero p.about{margin-top:16px;color:var(--mute);max-width:500px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.btn{display:inline-flex;align-items:center;gap:9px;padding:14px 26px;border-radius:40px;font-weight:600;background:rgba(255,255,255,.75);border:1px solid #fff;box-shadow:0 8px 22px rgba(50,60,120,.12);transition:transform .3s var(--ease),box-shadow .3s}
.btn.blue{color:#fff;border:0;background:linear-gradient(135deg,#0a84ff,#5e5ce6);box-shadow:0 12px 28px rgba(60,100,255,.38)}
.btn:hover{transform:translateY(-3px) scale(1.03)}.btn:active{transform:scale(.96)}
.pic{position:relative;animation:float 6s ease-in-out infinite}
.pic::before{content:"";position:absolute;inset:-5px;border-radius:48px;background:conic-gradient(#0a84ff,#bf5af2,#ff375f,#ff9f0a,#30d158,#0a84ff);filter:blur(22px);opacity:.55}
.pic img{position:relative;display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:top;border-radius:44px;border:6px solid #fff;background:#fff}
.badge{position:absolute;display:flex;align-items:center;gap:9px;padding:10px 16px;border-radius:20px;font-size:13px;font-weight:700;animation:float 4.5s ease-in-out infinite}
.badge svg{color:var(--blue)}.b1{left:-34px;bottom:52px}.b2{right:-18px;top:26px;animation-delay:-2s}
@keyframes float{50%{transform:translateY(-11px)}}
@keyframes up{from{opacity:0;transform:translateY(36px) scale(.97)}}
section{padding:54px 0;scroll-margin-top:60px}
h2{font-size:clamp(28px,4vw,40px);font-weight:800;letter-spacing:-.03em;margin-bottom:24px}
h3{font-size:18px;letter-spacing:-.01em;line-height:1.35}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
.grid article{padding:26px;transition:transform .45s var(--ease),box-shadow .45s,opacity .8s}
.grid article:hover{transform:translateY(-8px) scale(1.02);box-shadow:inset 0 1px 0 #fff,0 28px 60px rgba(60,70,160,.22)}
.grid p{color:var(--mute);font-size:15px;margin-top:5px}
.ic,.logo{display:grid;place-items:center;width:52px;height:52px;flex:none;border-radius:15px;color:#fff;background:linear-gradient(145deg,var(--c1),var(--c2));box-shadow:0 10px 22px color-mix(in srgb,var(--c1) 38%,transparent);margin-bottom:16px}
.ic svg{width:26px;height:26px}.logo{margin:0;font-size:22px;font-weight:800}
.job{padding:26px;margin-bottom:18px}.row{display:flex;flex-wrap:wrap;align-items:center;gap:15px}
.row p{color:var(--mute);font-size:14px}.chip{margin-left:auto;padding:6px 14px;border-radius:30px;background:#fff;font-size:12.5px;font-weight:600;color:var(--blue)}
.job ul{list-style:none;margin-top:18px}.job li{padding:12px 0 12px 30px;position:relative;border-top:1px solid rgba(60,60,90,.1)}
.job li::before{content:"✓";position:absolute;left:4px;color:var(--blue);font-weight:800}
.list{padding:6px 24px}.list>div{display:flex;align-items:center;gap:16px;padding:18px 0}.list>div+div{border-top:1px solid rgba(60,60,90,.1)}
.list .ic{margin:0}.list p{color:var(--mute);font-size:14px}
.cta{text-align:center;padding:54px 24px;border-radius:44px}.cta h2{margin-bottom:6px}.cta .btns{justify-content:center}
footer{text-align:center;font-size:13px;color:var(--mute);padding:8px 0 44px}
.js .rv{opacity:0;translate:0 44px;transition:opacity .8s var(--ease) var(--d,0s),translate .8s var(--ease) var(--d,0s),transform .45s var(--ease),box-shadow .45s}
.js .rv.in{opacity:1;translate:0 0}
@media(max-width:780px){
nav{top:auto;bottom:max(12px,env(safe-area-inset-bottom));width:calc(100% - 28px);justify-content:space-around}
nav a{flex:1;flex-direction:column;gap:2px;padding:7px 0;font-size:11px}
header{padding-top:20px}.hero{grid-template-columns:1fr;text-align:center;padding:30px 22px;gap:30px}
.pic{width:min(240px,100%);margin:auto;order:-1}.btns{justify-content:center}.b1{left:-38px}.b2{right:-30px}
.chip{margin-left:0}section{padding:36px 0}footer{padding-bottom:110px}}
@media(prefers-reduced-motion:reduce){*,*::before{animation:none!important;transition:none!important}.js .rv{opacity:1;translate:none}html{scroll-behavior:auto}}
'''
JS='''
document.documentElement.classList.add('js');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const links=[...document.querySelectorAll('nav a')];
function spy(){let cur=links[0];links.forEach(a=>{if(document.querySelector(a.hash).getBoundingClientRect().top<innerHeight*.4)cur=a});
if(innerHeight+scrollY>=document.body.scrollHeight-4)cur=links[links.length-1];links.forEach(a=>a.classList.toggle('on',a===cur))}
addEventListener('scroll',spy,{passive:true});spy();
'''
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Syed Mujahid Hussain | Office Assistant in Doha</title>
<meta name="description" content="Office Assistant based in Doha, Qatar: front desk, correspondence, scheduling, travel arrangements and filing.">
<style>{CSS}</style></head><body>
<div class="bg"><i></i><i></i><i></i><i></i></div>
<nav class="glass">{tabs}</nav>
<header id="home"><div class="w"><div class="glass hero"><div>
<span class="status"><i></i>Available for work</span>
<h1>Syed Mujahid <span>Hussain</span></h1><p class="role">Office Assistant · Doha, Qatar</p>
<p class="about">Motivated and responsible office professional with experience in front desk support, correspondence, scheduling and travel arrangements. Proficient in MS Office, with strong attention to detail and customer service.</p>
<div class="btns"><a class="btn blue" href="#contact">{icon(I["chat"])}Hire Me</a><a class="btn" href="#experience">View Experience</a></div></div>
<div class="pic"><img src="photo.jpg" width="340" height="425" alt="Syed Mujahid Hussain">
<span class="badge glass b1">{icon(I["work"])}Office Assistant</span><span class="badge glass b2">{icon(I["globe"])}3 Languages</span></div></div></div></header>
<main>
<section id="skills"><div class="w"><h2 class="rv">What I Do</h2><div class="grid">{services}</div></div></section>
<section id="experience"><div class="w"><h2 class="rv">Experience</h2>{jobs}</div></section>
<section><div class="w"><h2 class="rv">Education &amp; Languages</h2><div class="glass list rv">
<div><span class="ic" style="--c1:#5e5ce6;--c2:#0a84ff">{icon(I["cap"])}</span><div><h3>Higher Secondary Certificate</h3><p>Wisdom College, Hangu, Pakistan</p></div></div>
<div><span class="ic" style="--c1:#30d158;--c2:#40c8e0">{icon(I["globe"])}</span><div><h3>Languages</h3><p>Urdu (native), English, Hindi</p></div></div></div></div></section>
<section id="contact"><div class="w"><div class="glass cta rv"><h2>Let's Work Together</h2><p>Open to office and administrative opportunities.</p>
<div class="btns"><a class="btn blue" href="https://wa.me/97466823458">{icon(I["chat"])}WhatsApp</a><a class="btn" href="mailto:syedmujahidhussain82@gmail.com">{icon(I["mail"])}Email</a><a class="btn" href="tel:+97466823458">{icon(I["phone"])}+974 6682 3458</a></div></div></div></section>
</main>
<footer>© 2026 Syed Mujahid Hussain</footer>
<script>{JS}</script></body></html>'''
open("index.html","w").write(html)
