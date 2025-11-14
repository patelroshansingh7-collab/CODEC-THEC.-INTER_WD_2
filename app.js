function openCourse(id){
fetch(`/api/course/${id}`).then(r=>r.json()).then(c=>{
// small modal-like open — for demo we just alert
const html = `Course: ${c.title}\n${c.description}`
alert(html)
})
}


async function enroll(userId, courseId){
await fetch('/api/enroll', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({user_id:userId,course_id:courseId})})
alert('Enrolled!')
}