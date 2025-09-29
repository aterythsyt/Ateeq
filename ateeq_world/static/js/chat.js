(function () {
    const toggleButton = document.getElementById('chat-toggle');
    const closeButton = document.getElementById('chat-close');
    const chatWindow = document.querySelector('.chat-window');
    const chatForm = document.getElementById('chat-form');
    const chatMessages = document.getElementById('chat-messages');
    const nameInput = document.getElementById('chat-name');
    const emailInput = document.getElementById('chat-email');
    const messageInput = document.getElementById('chat-message');

    if (!chatWindow || !chatForm) {
        return;
    }

    const getCookie = (name) => {
        const value = `; ${document.cookie}`;
        const parts = value.split(`; ${name}=`);
        if (parts.length === 2) {
            return parts.pop().split(';').shift();
        }
    };

    const toggleChat = (show) => {
        if (show) {
            chatWindow.classList.add('open');
            toggleButton.classList.add('d-none');
        } else {
            chatWindow.classList.remove('open');
            toggleButton.classList.remove('d-none');
        }
    };

    toggleButton.addEventListener('click', () => toggleChat(true));
    closeButton.addEventListener('click', () => toggleChat(false));

    const renderMessages = (messages) => {
        chatMessages.innerHTML = '';
        if (!messages.length) {
            chatMessages.innerHTML = '<div class="text-center text-muted small">Say hello 👋</div>';
            return;
        }
        messages.forEach((msg) => {
            const wrapper = document.createElement('div');
            wrapper.className = `chat-message ${msg.is_admin ? 'admin' : 'visitor'}`;
            const bubble = document.createElement('div');
            bubble.className = 'bubble';
            bubble.textContent = msg.message;
            const time = document.createElement('div');
            time.className = 'small text-muted mt-1';
            time.textContent = msg.timestamp;
            wrapper.appendChild(bubble);
            wrapper.appendChild(time);
            chatMessages.appendChild(wrapper);
        });
        chatMessages.scrollTop = chatMessages.scrollHeight;
    };

    const loadMessages = () => {
        fetch('/chat/messages/')
            .then((response) => response.json())
            .then((data) => {
                if (data.messages) {
                    renderMessages(data.messages);
                }
            })
            .catch(() => {
                // fail silently
            });
    };

    const sendMessage = (payload) => {
        const csrfToken = getCookie('csrftoken');
        return fetch('/chat/send/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken || '',
            },
            body: JSON.stringify(payload),
        }).then((response) => {
            if (!response.ok) {
                throw new Error('Failed to send message');
            }
            return response.json();
        });
    };

    chatForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const message = messageInput.value.trim();
        if (!message) {
            return;
        }
        const payload = {
            message,
            name: nameInput.value.trim(),
            email: emailInput.value.trim(),
        };
        messageInput.value = '';
        sendMessage(payload)
            .then(() => loadMessages())
            .catch(() => {
                messageInput.value = message;
            });
    });

    loadMessages();
    setInterval(loadMessages, 5000);
})();
