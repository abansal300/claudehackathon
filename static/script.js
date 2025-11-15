document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('designForm');
    const floorPlanInput = document.getElementById('floor_plan');
    const roomPhotosInput = document.getElementById('room_photos');
    const floorPlanStatus = document.getElementById('floorPlanStatus');
    const roomPhotoStatus = document.getElementById('roomPhotoStatus');
    const preferencesSection = document.getElementById('preferencesSection');
    const results = document.getElementById('results');
    const errorDiv = document.getElementById('error');
    const submitBtn = document.getElementById('submitBtn');
    const productGrid = document.getElementById('productGrid');
    const threeDSection = document.getElementById('3dEnvironmentSection');
    const generate3DBtn = document.getElementById('generate3DBtn');
    const threeDViewerContainer = document.getElementById('3dViewerContainer');
    const threeDIframe = document.getElementById('3dIframe');
    const fullscreenToggle = document.getElementById('fullscreenToggle');
    
    // Store original parent for restoration
    let originalParent = null;
    
    // Verify elements exist
    if (!threeDSection) {
        console.error('3D Environment Section element not found!');
    }
    if (!generate3DBtn) {
        console.error('Generate 3D Button element not found!');
    }
    
    // Store analysis data for 3D environment creation
    let currentAnalysisData = null;

    // Handle floor plan upload
    floorPlanInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            floorPlanStatus.textContent = 'Uploaded';
            floorPlanStatus.classList.add('uploaded');
            // Show preferences after floor plan is uploaded
            preferencesSection.classList.remove('hidden');
        } else {
            floorPlanStatus.textContent = 'Not Uploaded';
            floorPlanStatus.classList.remove('uploaded');
        }
    });

    // Handle room photos upload
    roomPhotosInput.addEventListener('change', function(e) {
        const files = Array.from(e.target.files);
        if (files.length > 0) {
            const count = files.length;
            roomPhotoStatus.textContent = `${count} Photo${count > 1 ? 's' : ''} Uploaded`;
            roomPhotoStatus.classList.add('uploaded');
        } else {
            roomPhotoStatus.textContent = 'Not Uploaded';
            roomPhotoStatus.classList.remove('uploaded');
        }
    });

    // Form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Hide previous results/errors
        results.classList.add('hidden');
        errorDiv.classList.add('hidden');
        productGrid.classList.add('hidden');
        threeDSection.classList.add('hidden');
        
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
                
                // Display products in grid
                if (data.products && data.products.length > 0) {
                    displayProducts(data.products);
                    productGrid.classList.remove('hidden');
                }
                
                // Store data for 3D environment creation
                currentAnalysisData = {
                    floor_plan_path: data.floor_plan_path,
                    products: data.products || [],
                    style: data.style || 'modern',
                    budget: data.budget || 'medium'
                };
                
                // Show 3D environment section if we have a floor plan
                if (threeDSection && data.floor_plan_path) {
                    threeDSection.classList.remove('hidden');
                    if (threeDViewerContainer) {
                        threeDViewerContainer.classList.add('hidden');
                    }
                }
                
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

    // Handle 3D environment generation
    if (generate3DBtn) {
        generate3DBtn.addEventListener('click', async function() {
            if (!currentAnalysisData) {
                errorDiv.textContent = 'Please analyze your room first.';
                errorDiv.classList.remove('hidden');
                return;
            }

            generate3DBtn.disabled = true;
            generate3DBtn.querySelector('.btn-text').style.display = 'none';
            generate3DBtn.querySelector('.btn-loading').style.display = 'inline';
            if (threeDViewerContainer) {
                threeDViewerContainer.classList.add('hidden');
            }
            errorDiv.classList.add('hidden');

            try {
                const response = await fetch('/api/create-3d-environment', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(currentAnalysisData)
                });

                const data = await response.json();

                if (response.ok && data.success) {
                    // Load the 3D environment in iframe
                    if (threeDIframe) {
                        threeDIframe.src = data.environment_url;
                    }
                    if (threeDViewerContainer) {
                        threeDViewerContainer.classList.remove('hidden');
                        
                        // Store original parent before moving
                        if (!originalParent) {
                            originalParent = threeDViewerContainer.parentElement;
                        }
                        
                        // Move container to body for fullscreen (outside .container)
                        document.body.appendChild(threeDViewerContainer);
                        
                        // Automatically enter fullscreen mode
                        threeDViewerContainer.classList.add('fullscreen');
                        document.body.classList.add('fullscreen-active');
                        if (fullscreenToggle) {
                            fullscreenToggle.textContent = '✕ Exit Fullscreen';
                        }
                        document.body.style.overflow = 'hidden';
                        document.body.style.overflowY = 'hidden';
                        document.documentElement.style.overflow = 'hidden';
                        document.documentElement.style.overflowY = 'hidden';
                        document.body.style.margin = '0';
                        document.body.style.padding = '0';
                        
                        // Force resize and recalculate
                        setTimeout(() => {
                            window.dispatchEvent(new Event('resize'));
                            // Force iframe to recalculate size
                            if (threeDIframe) {
                                threeDIframe.style.width = '100vw';
                                threeDIframe.style.height = '100vh';
                                threeDIframe.style.display = 'block';
                            }
                            // Ensure container is full size
                            threeDViewerContainer.style.width = '100vw';
                            threeDViewerContainer.style.height = '100vh';
                        }, 100);
                    }
                } else {
                    errorDiv.textContent = data.error || 'Failed to create 3D environment. Please try again.';
                    errorDiv.classList.remove('hidden');
                    errorDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            } catch (error) {
                errorDiv.textContent = 'Network error. Please check your connection and try again.';
                errorDiv.classList.remove('hidden');
                errorDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
            } finally {
                generate3DBtn.disabled = false;
                generate3DBtn.querySelector('.btn-text').style.display = 'inline';
                generate3DBtn.querySelector('.btn-loading').style.display = 'none';
            }
        });
    } else {
        console.error('Generate 3D button not found - cannot attach event listener');
    }

    // Handle fullscreen toggle button
    if (fullscreenToggle && threeDViewerContainer) {
        fullscreenToggle.addEventListener('click', function(e) {
            e.stopPropagation(); // Prevent triggering container click
            toggleFullscreen();
        });

        // Click on container to toggle fullscreen (but not on the button)
        threeDViewerContainer.addEventListener('click', function(e) {
            // Only toggle if clicking on the container itself, not buttons or iframe
            if (e.target === threeDViewerContainer) {
                toggleFullscreen();
            }
        });
    }

    function toggleFullscreen() {
        if (!threeDViewerContainer) return;
        
        const isEnteringFullscreen = !threeDViewerContainer.classList.contains('fullscreen');
        
        threeDViewerContainer.classList.toggle('fullscreen');
        
        if (threeDViewerContainer.classList.contains('fullscreen')) {
            // Store original parent if not stored yet
            if (!originalParent) {
                originalParent = threeDViewerContainer.parentElement;
            }
            
            // Move to body (outside any container constraints)
            if (threeDViewerContainer.parentElement !== document.body) {
                document.body.appendChild(threeDViewerContainer);
            }
            
            if (fullscreenToggle) {
                fullscreenToggle.textContent = '✕ Exit Fullscreen';
            }
            // Hide other page content when in fullscreen
            document.body.classList.add('fullscreen-active');
            document.body.style.overflow = 'hidden';
            document.body.style.overflowY = 'hidden';
            document.body.style.margin = '0';
            document.body.style.padding = '0';
            document.documentElement.style.overflow = 'hidden';
            document.documentElement.style.overflowY = 'hidden';
            
            // Force iframe to full size
            setTimeout(() => {
                window.dispatchEvent(new Event('resize'));
                if (threeDIframe) {
                    threeDIframe.style.width = '100vw';
                    threeDIframe.style.height = '100vh';
                    threeDIframe.style.display = 'block';
                }
                threeDViewerContainer.style.width = '100vw';
                threeDViewerContainer.style.height = '100vh';
            }, 50);
        } else {
            if (fullscreenToggle) {
                fullscreenToggle.textContent = '⛶ Fullscreen';
            }
            document.body.classList.remove('fullscreen-active');
            document.body.style.overflow = '';
            document.body.style.overflowY = 'auto';
            document.body.style.margin = '';
            document.body.style.padding = '';
            document.documentElement.style.overflow = '';
            document.documentElement.style.overflowY = 'auto';
            
            // Move back to original location
            if (originalParent && originalParent !== document.body) {
                originalParent.appendChild(threeDViewerContainer);
            }
        }
    }

    // Handle ESC key to exit fullscreen
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && threeDViewerContainer && threeDViewerContainer.classList.contains('fullscreen')) {
            toggleFullscreen();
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

function displayProducts(products) {
    const productGrid = document.getElementById('productGrid');
    if (!productGrid || !products || products.length === 0) return;
    
    productGrid.innerHTML = products.map(product => `
        <div class="product-card">
            <div class="product-card-image">
                ${product.name || 'Product'}
            </div>
            <div class="product-card-name">${product.name || 'Unnamed Product'}</div>
        </div>
    `).join('');
}

function parseProductsFromRecommendations(text) {
    // Simple product extraction from recommendations text
    const products = [];
    const lines = text.split('\n');
    let inProductSection = false;
    
    for (const line of lines) {
        if (line.includes('Products') && line.includes('Items')) {
            inProductSection = true;
            continue;
        }
        if (inProductSection && (line.match(/^\d+\./) || line.startsWith('##'))) {
            break;
        }
        if (inProductSection && (line.startsWith('-') || line.startsWith('*'))) {
            const match = line.match(/\[(.*?)\]\s*(.*?)(?:\s*-\s*|$)/);
            if (match) {
                products.push({
                    category: match[1],
                    name: match[2].trim()
                });
            }
        }
    }
    
    return products;
}

