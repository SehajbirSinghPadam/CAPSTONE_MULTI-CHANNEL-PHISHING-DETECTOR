# HuggingFace Spaces Deployment Guide

## Quick Start

This project is ready to deploy on **HuggingFace Spaces** using Docker.

### Prerequisites

1. **HuggingFace Account** - Create one at https://huggingface.co
2. **GitHub Repository** - Your code repository (already set up)
3. **API Keys** (optional but recommended):
   - VirusTotal API Key: https://www.virustotal.com/gui/home/upload
   - Google Safe Browsing API Key: https://console.cloud.google.com

---

## Deployment Steps

### 1. Create a New Space on HuggingFace

1. Go to https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Fill in details:
   - **Space name:** `phishing-detection` (or your preference)
   - **License:** MIT (or your choice)
   - **Space SDK:** `Docker`
   - **Visibility:** Public or Private

### 2. Clone Your Space

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection
cd phishing-detection
```

### 3. Copy Project Files

Copy all files from your project's `Capstone-` directory to the cloned Space directory:

```bash
# Copy all project files
cp -r /path/to/Capstone-/* .
```

### 4. Set Secret API Keys

In HuggingFace Space Settings → Secrets:

| Secret Name | Value |
|------------|-------|
| `VT_API_KEY` | Your VirusTotal API key |
| `GOOGLE_API_KEY` | Your Google Safe Browsing API key |

**Note:** These are injected as environment variables automatically during deployment.

### 5. Push to HuggingFace

```bash
git add .
git commit -m "Deploy phishing detection to HuggingFace Spaces"
git push
```

HuggingFace will automatically:
- Build the Docker image
- Start the container
- Expose it at: `https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection`

---

## File Structure

```
Capstone-/
├── Dockerfile                 # HuggingFace Space Docker config
├── .env.example              # Template for environment variables
├── run_server.py             # FastAPI server (port 7860 default)
├── requirements.txt          # Python dependencies
├── backend/                  # FastAPI routes & services
├── models/                   # Trained models
│   └── multi_channel_phishing.pth
├── frontend/                 # Static HTML/CSS/JS
└── README_HUGGINGFACE.md     # This file
```

---

## Configuration

### Environment Variables

The following environment variables are automatically set by HuggingFace:
- `SPACE_ID` - Your Space ID
- `SPACE_PERSISTENT_STORAGE_PATH` - Persistent storage path (if enabled)

The following should be added as **Secrets** in Space Settings:
- `VT_API_KEY` - VirusTotal API key
- `GOOGLE_API_KEY` - Google Safe Browsing API key

Optional:
- `PORT` - Default: 7860 (HuggingFace standard)
- `ENVIRONMENT` - Default: production
- `LOG_LEVEL` - Default: info

### API Keys

The app gracefully handles missing API keys:
- If `VT_API_KEY` is missing, VirusTotal checks will be skipped
- If `GOOGLE_API_KEY` is missing, Google Safe Browsing checks will be skipped
- The app will still work with local ML model predictions

---

## Accessing Your App

Once deployed, access it at:

```
https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection
```

### Test Endpoints

```bash
# Health check
curl https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection/health

# Scan a URL
curl -X POST https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection/api/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'

# Get scan history
curl https://huggingface.co/spaces/YOUR_USERNAME/phishing-detection/api/history
```

---

## Port Configuration

- **HuggingFace Spaces:** 7860 (mandatory)
- **Local development:** 8080 (default)
- **Render (if used):** Auto-detected from environment

The `run_server.py` script automatically detects the environment and uses the correct port.

---

## Troubleshooting

### Build Fails with "torch not found"

**Solution:** Don't use Alpine Linux. The Dockerfile uses `python:3.9-slim` which has precompiled wheels for PyTorch.

### "Port 7860 not exposed"

**Solution:** The Dockerfile includes `EXPOSE 7860`. Make sure you're building from the correct Dockerfile.

### API Keys Not Working

**Solution:** 
1. Go to Space Settings → Secrets
2. Add your API keys there (not in `.env` files)
3. They'll be injected as environment variables

### Model Loading Errors

**Solution:** Ensure `models/multi_channel_phishing.pth` is committed to GitHub and included in your repository.

---

## Storage Notes

HuggingFace Spaces by default don't persist data between restarts. If you need persistent storage (for scan history, logs, etc.):

1. Go to Space Settings → Persistent Subdirectories
2. Add a directory like `/data` for persistent storage
3. Update `backend/routes/history.py` to use `/data` instead of local paths

---

## Performance Tips

1. **Model Loading:** The model is loaded once at startup
2. **Caching:** Responses are cached to reduce API calls
3. **Async Processing:** FastAPI handles concurrent requests efficiently
4. **Memory:** If you exceed limits, disable non-essential services (SHAP, etc.)

---

## Next Steps

1. Deploy to HuggingFace Spaces
2. Test the API and frontend
3. Share your Space with others
4. Monitor usage in Space Settings → Analytics

---

For more info, see:
- [HuggingFace Spaces Docs](https://huggingface.co/docs/hub/spaces)
- [HuggingFace Docker Guide](https://huggingface.co/docs/hub/spaces-config-reference#dockerfile)
