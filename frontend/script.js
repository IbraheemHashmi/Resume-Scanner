const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const browseBtn = document.getElementById('browseBtn');
const fileList = document.getElementById('fileList');
const scanBtn = document.getElementById('scanBtn');
const loader = document.getElementById('loader');
const resultsSection = document.getElementById('resultsSection');
const resultsList = document.getElementById('resultsList');
const jobDescription = document.getElementById('jobDescription');

let selectedFiles = [];

// Drag and Drop Handlers
['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

['dragenter', 'dragover'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
});

['dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
});

dropZone.addEventListener('drop', handleDrop, false);
browseBtn.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', function() { handleFiles(this.files); });

function handleDrop(e) {
    const dt = e.dataTransfer;
    const files = dt.files;
    handleFiles(files);
}

function handleFiles(files) {
    const newFiles = Array.from(files).filter(file => file.type === 'application/pdf');
    if (newFiles.length < files.length) {
        alert("Only PDF files are supported.");
    }
    selectedFiles = [...selectedFiles, ...newFiles];
    updateFileList();
}

function updateFileList() {
    fileList.innerHTML = '';
    selectedFiles.forEach((file, index) => {
        const item = document.createElement('div');
        item.className = 'file-item';
        item.innerHTML = `
            <span>📄 ${file.name}</span>
            <span class="remove-btn" onclick="removeFile(${index})">[x]</span>
        `;
        fileList.appendChild(item);
    });
}

function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
}

// Submit Data to API
scanBtn.addEventListener('click', async () => {
    if (!jobDescription.value.trim()) {
        alert("Please enter a Job Description.");
        return;
    }
    if (selectedFiles.length === 0) {
        alert("Please upload at least one PDF resume.");
        return;
    }

    // Prepare FormData
    const formData = new FormData();
    formData.append("job_description", jobDescription.value);
    selectedFiles.forEach(file => {
        formData.append("files", file);
    });

    // Show Loader
    loader.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    scanBtn.disabled = true;

    try {
        const response = await fetch('/api/rank', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            displayResults(data.results);
        } else {
            alert("Error processing resumes.");
        }
    } catch (error) {
        console.error(error);
        alert("API Error: Make sure the backend server is running.");
    } finally {
        loader.classList.add('hidden');
        scanBtn.disabled = false;
    }
});

function displayResults(results) {
    resultsList.innerHTML = '';
    
    results.forEach(result => {
        const row = document.createElement('div');
        row.className = 'result-row';
        row.innerHTML = `
            <div class="result-name">📄 ${result.filename}</div>
            <div class="result-score">${result.score}%</div>
        `;
        resultsList.appendChild(row);
    });
    
    resultsSection.classList.remove('hidden');
}
