// Chat UI Elements
const chatMessages = document.getElementById('chatMessages');
const chatInput = document.getElementById('chatInput');
const chatSendBtn = document.getElementById('chatSendBtn');

// Store the latest enhancement data for download
let latestEnhancementData = null;

// Auto-resize textarea
function autoResizeTextarea() {
    chatInput.style.height = 'auto';
    chatInput.style.height = Math.min(chatInput.scrollHeight, 120) + 'px';
}

// Add message to chat
function appendMessage(role, contentNode) {
    const wrapper = document.createElement('div');
    wrapper.className = `message ${role}`;

    const bubble = document.createElement('div');
    bubble.className = 'bubble';

    if (typeof contentNode === 'string') {
        bubble.textContent = contentNode;
    } else {
        bubble.appendChild(contentNode);
    }

    wrapper.appendChild(bubble);
    chatMessages.appendChild(wrapper);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Render enhanced prompt with simplified interface
function renderEnhancedPrompt(data) {
    const container = document.createElement('div');
    
    // Enhanced prompt text
    const promptText = document.createElement('div');
    promptText.style.marginBottom = '24px';
    promptText.style.lineHeight = '1.6';
    promptText.style.padding = '20px';
    promptText.style.background = '#1a1a1a';
    promptText.style.borderRadius = '12px';
    promptText.style.border = '1px solid #333333';
    promptText.innerHTML = `
        <strong style="color: #4a9eff; font-size: 18px;">✨ Enhanced Prompt:</strong><br><br>
        <div style="color: #ffffff; font-size: 16px; line-height: 1.7;">${data.enhanced_prompt}</div>
    `;
    
    // Quality score badge
    const scoreBadge = document.createElement('div');
    scoreBadge.style.display = 'inline-block';
    scoreBadge.style.background = '#4a9eff';
    scoreBadge.style.color = '#ffffff';
    scoreBadge.style.padding = '10px 20px';
    scoreBadge.style.borderRadius = '25px';
    scoreBadge.style.fontSize = '14px';
    scoreBadge.style.fontWeight = '600';
    scoreBadge.style.marginBottom = '20px';
    scoreBadge.style.boxShadow = '0 4px 15px rgba(74, 158, 255, 0.3)';
    scoreBadge.textContent = `Quality Score: ${data.score.toFixed(1)}/10`;
    
    // JSON output with dark theme
    const jsonContainer = document.createElement('div');
    jsonContainer.className = 'json-output';
    
    const jsonHeader = document.createElement('div');
    jsonHeader.className = 'json-header';
    
    const jsonTitle = document.createElement('h4');
    jsonTitle.className = 'json-title';
    jsonTitle.textContent = '📄 Structured JSON Output';
    
    jsonHeader.appendChild(jsonTitle);
    
    const pre = document.createElement('pre');
    pre.textContent = JSON.stringify(data.json_format, null, 2);
    
    // Copy and Download buttons below the JSON output
    const actions = document.createElement('div');
    actions.className = 'msg-actions';
    actions.style.marginTop = '20px';
    actions.style.justifyContent = 'center';
    
    const copyBtn = document.createElement('button');
    copyBtn.textContent = '📋 Copy JSON';
    copyBtn.onclick = () => {
        navigator.clipboard.writeText(JSON.stringify(data.json_format, null, 2)).then(() => {
            const originalText = copyBtn.textContent;
            copyBtn.textContent = '✅ Copied!';
            setTimeout(() => (copyBtn.textContent = originalText), 2000);
        }).catch(err => {
            console.error('Failed to copy:', err);
            alert('Failed to copy to clipboard');
        });
    };

    const downloadBtn = document.createElement('button');
    downloadBtn.textContent = '⬇️ Download';
    downloadBtn.onclick = () => {
        downloadJSON(data);
    };

    actions.appendChild(copyBtn);
    actions.appendChild(downloadBtn);
    
    jsonContainer.appendChild(jsonHeader);
    jsonContainer.appendChild(pre);
    jsonContainer.appendChild(actions);
    
    // Assemble everything
    container.appendChild(scoreBadge);
    container.appendChild(promptText);
    container.appendChild(jsonContainer);
    
    appendMessage('assistant', container);
}

// Download JSON function
function downloadJSON(data) {
    if (!data) {
        alert('No data available to download. Please enhance a prompt first.');
        return;
    }
    
    // Create a complete data object including all information
    const downloadData = {
        timestamp: new Date().toISOString(),
        original_prompt: data.original_prompt,
        enhanced_prompt: data.enhanced_prompt,
        score: data.score,
        improvements: data.improvements,
        techniques_applied: data.techniques_applied,
        components: data.components,
        json_format: data.json_format
    };
    
    // Convert data to JSON string
    const jsonString = JSON.stringify(downloadData, null, 2);
    
    // Create a blob with the JSON data
    const blob = new Blob([jsonString], { type: 'application/json' });
    
    // Create a temporary URL for the blob
    const url = URL.createObjectURL(blob);
    
    // Create a temporary anchor element for download
    const a = document.createElement('a');
    a.href = url;
    
    // Generate filename with timestamp
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-').slice(0, -5);
    a.download = `enhanced_prompt_${timestamp}.json`;
    
    // Trigger the download
    document.body.appendChild(a);
    a.click();
    
    // Clean up
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    // Show success feedback
    const downloadBtn = document.querySelector('.msg-actions button:last-child');
    if (downloadBtn) {
        const originalText = downloadBtn.textContent;
        downloadBtn.textContent = '✅ Downloaded!';
        setTimeout(() => (downloadBtn.textContent = originalText), 2000);
    }
}

// Send chat prompt
async function sendChatPrompt() {
    const text = chatInput.value.trim();
    if (!text) return;

    // Echo user message
    appendMessage('user', text);
    chatInput.value = '';
    autoResizeTextarea();

    // Show loading message
    const loadingMsg = document.createElement('div');
    loadingMsg.innerHTML = '<div class="loading"><div class="spinner"></div><span>Enhancing your prompt...</span></div>';
    appendMessage('assistant', loadingMsg);

    // Build request with defaults
    const requestData = {
        prompt: text,
        context: null,
        style: 'detailed',
        target_model: 'general',
        max_length: 500
    };

    try {
        const res = await fetch('/api/enhance', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(requestData)
        });
        
        if (!res.ok) throw new Error('Failed to enhance prompt');
        
        const data = await res.json();
        latestEnhancementData = data;
        
        // Remove loading message and show result
        chatMessages.removeChild(chatMessages.lastChild);
        renderEnhancedPrompt(data);
        
    } catch (err) {
        // Remove loading message and show error
        chatMessages.removeChild(chatMessages.lastChild);
        const errorNode = document.createElement('div');
        errorNode.style.color = '#ff6b6b';
        errorNode.style.padding = '16px';
        errorNode.style.background = '#2a1a1a';
        errorNode.style.borderRadius = '12px';
        errorNode.style.border = '1px solid #ff6b6b';
        errorNode.style.marginTop = '16px';
        errorNode.textContent = '❌ Error: ' + err.message;
        appendMessage('assistant', errorNode);
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    // Send button
    chatSendBtn.addEventListener('click', sendChatPrompt);

    // Enter to send, Shift+Enter for newline
    chatInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendChatPrompt();
        }
    });

    // Auto-resize textarea
    chatInput.addEventListener('input', autoResizeTextarea);
    
    // Focus on input
    chatInput.focus();
});
