const t=document.getElementById('theme');const saved=localStorage.getItem('zw-theme');if(saved)document.documentElement.dataset.theme=saved;
if(t)t.onclick=()=>{const n=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=n;localStorage.setItem('zw-theme',n)};
const s=document.getElementById('search');if(s)s.oninput=()=>{const q=s.value.toLowerCase();document.querySelectorAll('aside a').forEach(a=>a.style.display=a.textContent.toLowerCase().includes(q)?'':'none')};
