document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('designForm');
    const floorPlanInput = document.getElementById('floor_plan');
    const roomPhotosInput = document.getElementById('room_photos');
    const floorPlanPreview = document.getElementById('floorPlanPreview');
    const roomPhotosPreview = document.getElementById('roomPhotosPreview');
    const results = document.getElementById('results');
    const errorDiv = document.getElementById('error');
    const submitBtn = document.getElementById('submitBtn');

    // Handle floor plan preview
    floorPlanInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(e) {
                floorPlanPreview.innerHTML = `
                    <div class="file-preview-item">
                        <img src="${e.target.result}" alt="Floor Plan Preview">
                        <button class="remove-btn" onclick="clearFloorPlan()">×</button>
                    </div>
                `;
            };
            reader.readAsDataURL(file);
        }
    });

    // Handle room photos preview
    roomPhotosInput.addEventListener('change', function(e) {
        const files = Array.from(e.target.files);
        roomPhotosPreview.innerHTML = '';
        
        files.slice(0, 5).forEach((file, index) => {
            const reader = new FileReader();
            reader.onload = function(e) {
                const previewItem = document.createElement('div');
                previewItem.className = 'file-preview-item';
                previewItem.innerHTML = `
                    <img src="${e.target.result}" alt="Room Photo ${index + 1}">
                    <button class="remove-btn" onclick="removePhoto(${index})">×</button>
                `;
                roomPhotosPreview.appendChild(previewItem);
            };
            reader.readAsDataURL(file);
        });
    });

    // Form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Hide previous results/errors
        results.classList.add('hidden');
        errorDiv.classList.add('hidden');
        
        // Show loading state
        submitBtn.disabled = true;
        submitBtn.querySelector('.btn-text').style.display = 'none';
        submitBtn.querySelector('.btn-loading').style.display = 'inline';
        
        const formData = new FormData(form);
        
        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (response.ok && data.success) {
                // Display recommendations
                const recommendationsDiv = document.getElementById('recommendations');
                recommendationsDiv.innerHTML = formatRecommendations(data.recommendations);
                results.classList.remove('hidden');
                
                // Scroll to results
                results.scrollIntoView({ behavior: 'smooth', block: 'start' });
            } else {
                // Show error
                errorDiv.textContent = data.error || 'An error occurred. Please try again.';
                errorDiv.classList.remove('hidden');
                errorDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        } catch (error) {
            errorDiv.textContent = 'Network error. Please check your connection and try again.';
            errorDiv.classList.remove('hidden');
            errorDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } finally {
            // Reset button state
            submitBtn.disabled = false;
            submitBtn.querySelector('.btn-text').style.display = 'inline';
            submitBtn.querySelector('.btn-loading').style.display = 'none';
        }
    });
});

function formatRecommendations(text) {
    // Convert markdown-like formatting to HTML
    let html = text;
    
    // Headers
    html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
    html = html.replace(/^## (.*$)/gim, '<h3>$1</h3>');
    html = html.replace(/^# (.*$)/gim, '<h3>$1</h3>');
    
    // Bold text
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Lists
    html = html.replace(/^\* (.*$)/gim, '<li>$1</li>');
    html = html.replace(/^- (.*$)/gim, '<li>$1</li>');
    
    // Wrap consecutive list items in ul
    html = html.replace(/(<li>.*<\/li>\n?)+/g, function(match) {
        return '<ul>' + match + '</ul>';
    });
    
    // Numbered lists
    html = html.replace(/^\d+\. (.*$)/gim, '<li>$1</li>');
    
    // Line breaks
    html = html.replace(/\n/g, '<br>');
    
    return html;
}

function clearFloorPlan() {
    document.getElementById('floor_plan').value = '';
    document.getElementById('floorPlanPreview').innerHTML = '';
}

function removePhoto(index) {
    const input = document.getElementById('room_photos');
    const dt = new DataTransfer();
    const files = Array.from(input.files);
    
    files.forEach((file, i) => {
        if (i !== index) {
            dt.items.add(file);
        }
    });
    
    input.files = dt.files;
    
    // Re-trigger preview update
    input.dispatchEvent(new Event('change'));
}

function resetForm() {
    document.getElementById('designForm').reset();
    document.getElementById('floorPlanPreview').innerHTML = '';
    document.getElementById('roomPhotosPreview').innerHTML = '';
    document.getElementById('results').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

