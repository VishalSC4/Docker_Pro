function send(){

fetch("http://13.201.41.32:5000/login",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
username:document.getElementById("user").value,
password:document.getElementById("pass").value
})
})
.then(res=>res.json())
.then(data=>{
document.getElementById("msg").innerText=data.message;
})
.catch(e=>{
document.getElementById("msg").innerText="Error connecting backend";
});

}