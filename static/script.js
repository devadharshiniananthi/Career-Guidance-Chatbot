// =========================
// Send Message
// =========================

async function sendMessage() {

    const input = document.getElementById("message");
    const message = input.value.trim();

    if (message === "") return;

    const chatBox = document.getElementById("chat-box");

    // Show user message
    chatBox.innerHTML += `
        <div class="user-message">
            <p><strong>👤 You:</strong> ${message}</p>
        </div>
    `;

    // Clear input
    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        // Show bot response
        chatBox.innerHTML += `
            <div class="bot-message">

                <img src="/static/images/chatbot.png" width="50">

                <div class="bot-text">
               ${data.response
.replace(/📌\s*\*\*Description\*\*/g, "<strong style='color:black;font-size:18px;'>Description</strong>")
.replace(/🛠\s*\*\*Skills Required\*\*/g, "<strong style='color:black;font-size:18px;'>Skills Required</strong>")
.replace(/🎓\s*\*\*Recommended Courses\*\*/g, "<strong style='color:black;font-size:18px;'>Recommended Courses</strong>")
.replace(/💼\s*\*\*Top Companies\*\*/g, "<strong style='color:black;font-size:18px;'>Top Companies</strong>")
.replace(/💰\s*\*\*Average Salary\*\*/g, "<strong style='color:black;font-size:18px;'>Average Salary</strong>")
.replace(/🗺\s*\*\*Career Roadmap\*\*/g, "<strong style='color:black;font-size:18px;'>Career Roadmap</strong>")
.replace(/📈\s*\*\*Future Scope\*\*/g, "<strong style='color:black;font-size:18px;'>Future Scope</strong>")
.replace(/🌟\s*\*\*Career Opportunities\*\*/g, "<strong style='color:black;font-size:18px;'>Career Opportunities</strong>")
.replace(/📚\s*\*\*Subjects\*\*/g, "<strong style='color:black;font-size:18px;'>Subjects</strong>")
.replace(/^\*\s/gm, "&#8226; ")
.replace(/\$/g, "₹") 
.replace(/\n/g, "<br>")}
                </div>

            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

    }

    catch(error){

        chatBox.innerHTML += `
            <div class="bot-message">

                <img src="/static/images/chatbot.png" width="50">

                <div class="bot-text">
                    ❌ Unable to connect to the server.
                </div>

            </div>
        `;

    }

}


// =========================
// Quick Buttons
// =========================

function selectOption(option){

    document.getElementById("message").value = option;

    sendMessage();

}


// =========================
// Enter Key
// =========================

document.getElementById("message").addEventListener("keypress", function(event){

    if(event.key==="Enter"){

        sendMessage();

    }

});


// =========================
// Clear Chat
// =========================

function clearChat(){

    document.getElementById("chat-box").innerHTML = "";

}