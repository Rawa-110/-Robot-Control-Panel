function moveRobot(command){


document.getElementById("result").innerHTML =
"الأمر: " + command;


// إرسال الأمر للسيرفر

fetch("/move/" + command);


}



function voiceCommand(){


fetch("/voice")

.then(response=>response.json())

.then(data=>{


document.getElementById("result").innerHTML =
"الصوت: " + data.command;


});


}