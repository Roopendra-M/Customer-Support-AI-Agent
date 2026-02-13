async function sendMessage() {
    const inputField = document.getElementById('user-input');
    const message = inputField.value.trim();
    if (!message) return;

    // Add user message to chat
    addMessage(message, 'user-message');
    inputField.value = '';

    // Show loading state (optional)
    
    try {
        const response = await fetch('/api/handle_query', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        addMessage(data.response, 'bot-message');
    } catch (error) {
        console.error('Error:', error);
        addMessage('Sorry, something went wrong. Please try again later.', 'bot-message');
    }
}

function addMessage(text, className) {
    const chatBox = document.getElementById('chat-box');
    const messageElement = document.createElement('div');
    messageElement.classList.add('message', className);
    
    // Allow naive HTML rendering for simple formatting like **text**
    // Security note: In production, sanitize this!
    messageElement.innerHTML = text.replace(/\*\*(.*?)\*\*/g, '<b>$1</b>');
    
    chatBox.appendChild(messageElement);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}
