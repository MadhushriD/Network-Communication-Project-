const socket = io();
const $ = id => document.getElementById(id);
let myName = "", room = "", typingTimer;
function connection(ok){$("dot").style.background=ok?"#39b77b":"#e2a34b";$("connection").textContent=ok?"Connected to chat server":"Reconnecting…";}
socket.on("connect",()=>connection(true));
socket.on("disconnect",()=>connection(false));

$("joinForm").addEventListener("submit",e=>{
  e.preventDefault(); myName=$("username").value.trim(); room=$("room").value.trim();
  $("joinError").textContent="Joining room…";
  socket.emit("join_chat",{username:myName,room},reply=>{
    if(!reply?.ok){$("joinError").textContent=reply?.error||"Could not join. Check connection.";return;}
    myName=reply.username;room=reply.room;$("roomName").textContent=room;
    $("welcome").classList.add("hidden");$("chat").classList.remove("hidden");$("joinError").textContent="";$("messageInput").focus();
  });
});
function addMessage(m){
  $("messages").querySelector(".empty")?.remove();
  const row=document.createElement("div");row.className="msg"+(m.username===myName?" mine":"");
  const av=document.createElement("div");av.className="avatar";av.textContent=(m.username||"?")[0].toUpperCase();
  const body=document.createElement("div");body.className="msg-body";
  const meta=document.createElement("div");meta.className="meta";meta.textContent=`${m.username} · ${m.created_at}`;
  const bubble=document.createElement("div");bubble.className="bubble-msg";bubble.textContent=m.message;
  body.append(meta,bubble);row.append(av,body);$("messages").append(row);$("messages").scrollTop=$("messages").scrollHeight;
}
function system(m){const d=document.createElement("div");d.className="system";d.textContent=`${m.text} · ${m.created_at}`;$("messages").append(d);}
socket.on("chat_history",d=>{$("messages").innerHTML="";if(!d.messages.length){$("messages").innerHTML='<div class="empty"><b>Welcome to your room</b><p>Send the first message to start chatting.</p></div>';}else d.messages.forEach(addMessage);});
socket.on("new_message",addMessage);socket.on("system_message",system);
socket.on("user_list",d=>{$("userList").innerHTML="";$("memberCount").textContent=d.users.length;d.users.forEach(name=>{const li=document.createElement("li");li.textContent=name+(name===myName?" (you)":"");$("userList").append(li);});});
socket.on("user_typing",d=>$("typing").textContent=d.is_typing?`${d.username} is typing…`:"");
$("messageForm").addEventListener("submit",e=>{e.preventDefault();const message=$("messageInput").value.trim();if(!message)return;socket.emit("send_message",{message},r=>{if(r&&!r.ok)alert(r.error);});$("messageInput").value="";socket.emit("typing",{is_typing:false});});
$("messageInput").addEventListener("input",()=>{socket.emit("typing",{is_typing:true});clearTimeout(typingTimer);typingTimer=setTimeout(()=>socket.emit("typing",{is_typing:false}),900);});
$("leave").addEventListener("click",()=>{socket.disconnect();$("chat").classList.add("hidden");$("welcome").classList.remove("hidden");$("messages").innerHTML='<div class="empty"><b>Welcome to your room</b><p>Send the first message to start chatting.</p></div>';$("userList").innerHTML="";$("memberCount").textContent="0";setTimeout(()=>socket.connect(),150);});
