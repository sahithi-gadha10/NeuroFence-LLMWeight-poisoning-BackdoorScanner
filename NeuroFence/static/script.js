(() => {
  const fileInput = document.getElementById("model-file");
  const dropZone = document.getElementById("drop-zone");
  const browseButton = document.getElementById("browse-button");
  const fileCard = document.getElementById("file-card");
  const fileName = document.getElementById("file-name");
  const fileMeta = document.getElementById("file-meta");
  const removeButton = document.getElementById("remove-file");
  const startButton = document.getElementById("start-scan");
  const message = document.getElementById("upload-message");
  const progressTrack = document.getElementById("progress-track");
  const progressBar = document.getElementById("progress-bar");
  const allowedExtensions = new Set([".safetensors", ".pt", ".pth"]);
  const maxUploadSize = window.NEUROFENCE_MAX_UPLOAD_SIZE;
  let selectedFile = null;
  let uploading = false;

  const formatBytes = (bytes) => {
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    if (bytes < 1024 * 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
    return `${(bytes / (1024 * 1024 * 1024)).toFixed(2)} GB`;
  };

  const setMessage = (text, kind = "") => {
    message.textContent = text;
    message.className = `upload-message${kind ? ` ${kind}` : ""}`;
    message.hidden = !text;
  };

  const getExtension = (name) => {
    const dot = name.lastIndexOf(".");
    return dot < 0 ? "" : name.slice(dot).toLowerCase();
  };

  const selectFile = (file) => {
    if (uploading || !file) return;
    const extension = getExtension(file.name);
    if (!allowedExtensions.has(extension)) {
      selectedFile = null;
      fileCard.hidden = true;
      startButton.disabled = true;
      setMessage("Unsupported file type. Choose a .safetensors, .pt, or .pth model.", "error");
      return;
    }
    if (file.size === 0) {
      selectedFile = null;
      fileCard.hidden = true;
      startButton.disabled = true;
      setMessage("This file is empty. Choose a non-empty model file.", "error");
      return;
    }
    if (file.size > maxUploadSize) {
      selectedFile = null;
      fileCard.hidden = true;
      startButton.disabled = true;
      setMessage("This file exceeds the 2 GB upload limit.", "error");
      return;
    }

    selectedFile = file;
    fileName.textContent = file.name;
    fileMeta.textContent = `${formatBytes(file.size)} · ${extension.slice(1).toUpperCase()}`;
    fileCard.hidden = false;
    progressTrack.hidden = true;
    progressBar.style.width = "0%";
    startButton.disabled = false;
    setMessage("");
  };

  const resetSelection = () => {
    if (uploading) return;
    selectedFile = null;
    fileInput.value = "";
    fileCard.hidden = true;
    progressTrack.hidden = true;
    startButton.disabled = true;
    setMessage("");
  };

  browseButton.addEventListener("click", (event) => {
    event.stopPropagation();
    fileInput.click();
  });
  dropZone.addEventListener("click", (event) => {
    if (event.target !== browseButton) fileInput.click();
  });
  dropZone.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      fileInput.click();
    }
  });
  fileInput.addEventListener("change", () => selectFile(fileInput.files[0]));
  removeButton.addEventListener("click", resetSelection);

  ["dragenter", "dragover"].forEach((eventName) => {
    dropZone.addEventListener(eventName, (event) => {
      event.preventDefault();
      if (!uploading) dropZone.classList.add("drag-over");
    });
  });
  ["dragleave", "drop"].forEach((eventName) => {
    dropZone.addEventListener(eventName, (event) => {
      event.preventDefault();
      dropZone.classList.remove("drag-over");
    });
  });
  dropZone.addEventListener("drop", (event) => {
    if (event.dataTransfer.files.length > 0) selectFile(event.dataTransfer.files[0]);
  });

  startButton.addEventListener("click", () => {
    if (!selectedFile || uploading) return;

    const formData = new FormData();
    formData.append("model", selectedFile);
    const uploadRequest = new XMLHttpRequest();
    uploading = true;
    startButton.disabled = true;
    removeButton.disabled = true;
    progressTrack.hidden = false;
    setMessage("Uploading model…");

    uploadRequest.upload.addEventListener("progress", (event) => {
      if (!event.lengthComputable) return;
      const percent = Math.round((event.loaded / event.total) * 100);
      progressBar.style.width = `${percent}%`;
      setMessage(`Uploading model… ${percent}%`);
    });
    uploadRequest.addEventListener("load", () => {
      uploading = false;
      removeButton.disabled = false;
      let response;
      try {
        response = JSON.parse(uploadRequest.responseText);
      } catch {
        startButton.disabled = false;
        setMessage("The server returned an unreadable response. The scan was not started.", "error");
        return;
      }

      if (uploadRequest.status >= 200 && uploadRequest.status < 300) {
        progressBar.style.width = "100%";
        setMessage(response.message || "Upload complete. No security scan has been run.", "success");
        startButton.disabled = true;
      } else {
        startButton.disabled = false;
        setMessage(response.error || "Upload failed. Please try again.", "error");
      }
    });
    uploadRequest.addEventListener("error", () => {
      uploading = false;
      removeButton.disabled = false;
      startButton.disabled = false;
      setMessage("Could not reach the server. Check your connection and try again.", "error");
    });
    uploadRequest.open("POST", "/upload");
    uploadRequest.send(formData);
  });
})();
