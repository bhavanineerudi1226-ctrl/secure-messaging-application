document.querySelector('#send').addEventListener('click',async()=>{
 const status=document.querySelector('#status');
 const r=await fetch('/api/messages',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({to:document.querySelector('#to').value,message:document.querySelector('#message').value})});
 const data=await r.json();status.textContent=data.status==='sent'?'Message encrypted and sent.':(data.error||'Could not send message.');
 if(r.ok)location.reload();
});
