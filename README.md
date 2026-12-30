# ClipForge AI

ClipForge AI turns an authorized long-form video into short MP4 clips. The
current processing pipeline uses faster-whisper for speech transcription,
Anthropic for highlight selection and titles, OpenCV face detection for the
horizontal crop position, and FFmpeg for clip rendering and burned-in captions.

## What is available now

- Responsive French landing page and video workspace.
- Browser-persisted light/dark theme preference.
- Local video upload (`MP4`, `MOV`, `WebM`, `M4V`) with upload progress and cancel.
- HTTPS YouTube links for videos the user is authorized to process.
- Configurable clip count, target duration, and `9:16`, `1:1`, `16:9`, or `4:5` output.
- Background processing with job status, cancellation, preview, and individual MP4 downloads.
- SQLite job metadata and separate private source-file and public-output directories.
- Configurable file-size and video-duration limits.

There are no user accounts yet. A job ID is a bearer link: anyone who learns the
ID can view its status and cancel it. Do not upload confidential videos. Email
or Google login, password recovery, per-user libraries, subtitle editing,
administrator tools, and a durable external task queue are not implemented.

## Requirements

- Python 3.12 and FFmpeg (or Docker)
- An Anthropic API key
- Disk space and memory for the source video and rendered clips

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"
export CLIPFORGE_DATA_DIR="$PWD/data"
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000. `CLIPFORGE_DATA_DIR` contains SQLite job metadata,
private inputs, and generated clips. Keep it on a trusted local disk and back
it up if the projects matter.

## Docker

```bash
docker build -t clipforge .
docker run --rm -p 8000:8000 \
  -e ANTHROPIC_API_KEY="your-key" \
  -e CLIPFORGE_DATA_DIR=/data \
  -v "$PWD/data:/data" \
  clipforge
```

## Configuration

| Variable | Default | Description |
| --- | --- | --- |
| `ANTHROPIC_API_KEY` | unset | Required server-side API key; never put it in browser code. |
| `CLAUDE_MODEL` | `claude-sonnet-4-5` | Anthropic model used to select highlights. |
| `WHISPER_MODEL` | `small` | faster-whisper model name (`base` is used by the Render blueprint). |
| `CLIPFORGE_DATA_DIR` | `./data` | Root for SQLite, private inputs, and rendered clips. |
| `MAX_UPLOAD_BYTES` | `262144000` | Maximum uploaded source size in bytes (250 MiB). |
| `MAX_VIDEO_SECONDS` | `3600` | Maximum source-video duration. |
| `MAX_ACTIVE_JOBS` | `2` | In-process processing queue capacity. |
| `MAX_DAILY_JOBS` | `10` | Shared per-instance job allowance in a rolling 24-hour window. |

The Render blueprint sets a 100 MiB upload cap, a 30-minute video limit, one
active job, ten shared daily jobs, and the smaller Whisper `base` model to
reduce pressure on the free instance.

## Render deployment and storage limits

The included `render.yaml` remains on Render's free web-service plan. Its data
directory is `/tmp/clipforge-data`, which is **ephemeral**. Render can discard
the database, inputs, and clips on restart or redeploy. The in-process task
queue is also not a durable distributed queue; a restart interrupts a running
job. This configuration is suitable for trying the service, not for retaining
customer projects or promising production availability.

For retained projects, attach a paid Render persistent disk mounted at
`/var/data`, then set `CLIPFORGE_DATA_DIR=/var/data/clipforge` in the service
environment. Back up the data separately. For a scaled public product, move
media to private object storage and processing to a durable external task
queue before running multiple web instances.

Set `ANTHROPIC_API_KEY` as a secret environment variable in Render. Do not
commit API keys. The health endpoint is `GET /api/health`. Run the focused
unit checks with `python -m unittest discover -s tests`.

## Video rights and privacy

Only upload videos you own or have permission to process. The application
requires explicit confirmation before accepting an upload or YouTube URL.
Uploaded files are checked with `ffprobe`; private source files are stored
outside the public `/clips` static route. Generated clips are served through
unguessable job IDs, but there is no account-based authorization yet. Avoid
private or sensitive content, especially on the ephemeral public demo.
