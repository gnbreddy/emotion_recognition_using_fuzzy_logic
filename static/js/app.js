// Enhanced JavaScript functionality
class EmotionRecognitionApp {
    constructor() {
        this.selectedFile = null;
        this.currentResults = null;
        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        this.uploadArea = document.getElementById('uploadArea');
        this.fileInput = document.getElementById('fileInput');
        this.previewSection = document.getElementById('previewSection');
        this.previewImage = document.getElementById('previewImage');
        this.analyzeBtn = document.getElementById('analyzeBtn');
        this.uploadSection = document.getElementById('uploadSection');
        this.loadingSection = document.getElementById('loadingSection');
        this.resultsSection = document.getElementById('resultsSection');
        this.readMoreBtn = document.getElementById('readMoreBtn');
        this.detailsContent = document.getElementById('detailsContent');
        this.readMoreIcon = document.getElementById('readMoreIcon');
        this.tryAnotherBtn = document.getElementById('tryAnotherBtn');
        this.downloadBtn = document.getElementById('downloadBtn');
    }

    attachEventListeners() {
        this.uploadArea.addEventListener('click', () => this.fileInput.click());
        this.uploadArea.addEventListener('dragover', (e) => this.handleDragOver(e));
        this.uploadArea.addEventListener('dragleave', () => this.handleDragLeave());
        this.uploadArea.addEventListener('drop', (e) => this.handleDrop(e));
        this.fileInput.addEventListener('change', (e) => this.handleFileInput(e));
        this.analyzeBtn.addEventListener('click', () => this.analyzeImage());
        this.readMoreBtn.addEventListener('click', () => this.toggleDetails());
        this.tryAnotherBtn.addEventListener('click', () => this.resetToUpload());
        if (this.downloadBtn) {
            this.downloadBtn.addEventListener('click', () => this.downloadResults());
        }
    }

    handleDragOver(e) {
        e.preventDefault();
        this.uploadArea.classList.add('dragover');
    }

    handleDragLeave() {
        this.uploadArea.classList.remove('dragover');
    }

    handleDrop(e) {
        e.preventDefault();
        this.uploadArea.classList.remove('dragover');
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            this.handleFileSelect(file);
        } else {
            this.showToast('Please drop a valid image file', 'error');
        }
    }

    handleFileInput(e) {
        const file = e.target.files[0];
        if (file) {
            this.handleFileSelect(file);
        }
    }

    handleFileSelect(file) {
        // Validate file size (16MB)
        if (file.size > 16 * 1024 * 1024) {
            this.showToast('File size must be less than 16MB', 'error');
            return;
        }

        this.selectedFile = file;
        const reader = new FileReader();
        reader.onload = (e) => {
            this.previewImage.src = e.target.result;
            this.previewSection.classList.remove('hidden');
        };
        reader.readAsDataURL(file);
    }

    async analyzeImage() {
        if (!this.selectedFile) return;

        this.uploadSection.classList.add('hidden');
        this.loadingSection.classList.remove('hidden');

        const formData = new FormData();
        formData.append('image', this.selectedFile);

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (data.success) {
                this.currentResults = data;
                this.displayResults(data);
                this.showToast('Analysis complete!', 'success');
            } else {
                this.showToast('Error: ' + (data.error || 'Unknown error'), 'error');
                this.resetToUpload();
            }
        } catch (error) {
            this.showToast('Error: ' + error.message, 'error');
            this.resetToUpload();
        }
    }

    displayResults(data) {
        this.loadingSection.classList.add('hidden');
        this.resultsSection.classList.remove('hidden');

        // Enhancement banner
        if (data.was_enhanced) {
            document.getElementById('enhancementBanner').classList.remove('hidden');
        }

        // Emotion result
        const emotion = data.emotion_result.emotion;
        const emotionEmojis = {
            'happy': '😊', 'sad': '😢', 'angry': '😠',
            'surprise': '😲', 'fear': '😨', 'disgust': '🤢', 'neutral': '😐'
        };
        
        document.getElementById('emotionEmoji').textContent = emotionEmojis[emotion] || '😊';
        document.getElementById('emotionName').textContent = emotion.charAt(0).toUpperCase() + emotion.slice(1);
        document.getElementById('emotionConfidence').textContent = data.emotion_result.confidence + '%';

        // Display original image with filename
        document.getElementById('originalImage').src = data.original_image;
        document.getElementById('uploadedFileName').textContent = this.selectedFile.name;

        // Emotion bars with animation
        const emotionBars = document.getElementById('emotionBars');
        emotionBars.innerHTML = '';
        Object.entries(data.emotion_result.all_probabilities)
            .sort((a, b) => b[1] - a[1])
            .forEach(([emotion, prob]) => {
                const bar = document.createElement('div');
                bar.className = 'fade-in';
                bar.innerHTML = `
                    <div class="flex justify-between mb-1">
                        <span class="font-semibold text-gray-700">${emotionEmojis[emotion]} ${emotion.charAt(0).toUpperCase() + emotion.slice(1)}</span>
                        <span class="font-bold text-purple-600">${prob.toFixed(1)}%</span>
                    </div>
                    <div class="w-full bg-gray-200 rounded-full h-3">
                        <div class="metric-bar bg-gradient-to-r from-purple-600 to-pink-600 h-3 rounded-full" style="width: 0%"></div>
                    </div>
                `;
                emotionBars.appendChild(bar);
                
                // Animate bar
                setTimeout(() => {
                    bar.querySelector('.metric-bar').style.width = prob + '%';
                }, 100);
            });

        // Quality metrics
        document.getElementById('clarityScore').textContent = data.quality_metrics.clarity_score + '%';
        document.getElementById('qualityLevel').textContent = data.quality_metrics.quality_level;
        document.getElementById('blurScore').textContent = data.quality_metrics.blur_score.toFixed(1) + '%';
        document.getElementById('contrastScore').textContent = data.quality_metrics.contrast_score.toFixed(1) + '%';
        document.getElementById('brightnessScore').textContent = data.quality_metrics.brightness_score.toFixed(1) + '%';

        // Enhancement details
        if (data.was_enhanced && data.enhancement_details) {
            document.getElementById('enhancementDetails').classList.remove('hidden');
            const enhancementList = document.getElementById('enhancementList');
            enhancementList.innerHTML = '';
            data.enhancement_details.filters_applied.forEach(filter => {
                const li = document.createElement('li');
                li.className = 'text-gray-700 fade-in';
                li.innerHTML = `✓ ${filter}`;
                enhancementList.appendChild(li);
            });
        }
    }

    toggleDetails() {
        this.detailsContent.classList.toggle('open');
        this.readMoreIcon.style.transform = this.detailsContent.classList.contains('open') 
            ? 'rotate(180deg)' 
            : 'rotate(0deg)';
    }

    resetToUpload() {
        this.resultsSection.classList.add('hidden');
        this.loadingSection.classList.add('hidden');
        this.uploadSection.classList.remove('hidden');
        this.previewSection.classList.add('hidden');
        this.selectedFile = null;
        this.currentResults = null;
        this.fileInput.value = '';
        this.detailsContent.classList.remove('open');
        document.getElementById('enhancementBanner').classList.add('hidden');
    }

    downloadResults() {
        if (!this.currentResults) return;

        const report = this.generateReport(this.currentResults);
        const blob = new Blob([report], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `emotion-analysis-${Date.now()}.txt`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
        
        this.showToast('Report downloaded!', 'success');
    }

    generateReport(data) {
        return `
EMOTION RECOGNITION ANALYSIS REPORT
Generated: ${data.timestamp}
=====================================

DETECTED EMOTION: ${data.emotion_result.emotion.toUpperCase()}
Confidence: ${data.emotion_result.confidence}%

ALL EMOTION PROBABILITIES:
${Object.entries(data.emotion_result.all_probabilities)
    .sort((a, b) => b[1] - a[1])
    .map(([emotion, prob]) => `  ${emotion}: ${prob.toFixed(2)}%`)
    .join('\n')}

IMAGE QUALITY METRICS:
  Overall Clarity: ${data.quality_metrics.clarity_score}%
  Quality Level: ${data.quality_metrics.quality_level}
  Sharpness: ${data.quality_metrics.blur_score.toFixed(2)}%
  Contrast: ${data.quality_metrics.contrast_score.toFixed(2)}%
  Brightness: ${data.quality_metrics.brightness_score.toFixed(2)}%
  Enhancement Applied: ${data.was_enhanced ? 'Yes' : 'No'}

${data.was_enhanced ? `
ENHANCEMENT DETAILS:
  Filters Applied:
${data.enhancement_details.filters_applied.map(f => `    - ${f}`).join('\n')}
` : ''}

=====================================
Generated by Emotion Recognition System
        `.trim();
    }

    showToast(message, type = 'info') {
        const toast = document.createElement('div');
        toast.className = `toast ${type === 'error' ? 'bg-red-500' : 'bg-green-500'} text-white px-6 py-4 rounded-lg shadow-lg`;
        toast.textContent = message;
        document.body.appendChild(toast);
        
        setTimeout(() => {
            toast.style.animation = 'slideInRight 0.3s ease-out reverse';
            setTimeout(() => document.body.removeChild(toast), 300);
        }, 3000);
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new EmotionRecognitionApp();
});
